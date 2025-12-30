import pandas as pd
import numpy as np
from datetime import datetime
from pathlib import Path
import logging
from openpyxl import load_workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)


class KPIReportGenerator:
    """Generate KPI reports from campaign data"""
    
    def __init__(self):
        self.raw_data = None
        self.kpi_summary = None
        self.top_campaigns = None
        
    def load_data(self, file_paths):
        """
        Load campaign data from CSV files
        
        Args:
            file_paths: List of CSV file paths or single path
        """
        logger.info("Loading campaign data...")
        
        if isinstance(file_paths, (str, Path)):
            file_paths = [file_paths]
            
        dfs = []
        for file_path in file_paths:
            try:
                df = pd.read_csv(file_path)
                logger.info(f"Loaded {len(df)} campaigns from {file_path}")
                dfs.append(df)
            except Exception as e:
                logger.error(f"Failed to load {file_path}: {e}")
                
        if dfs:
            self.raw_data = pd.concat(dfs, ignore_index=True)
            logger.info(f"Total campaigns loaded: {len(self.raw_data)}")
        else:
            logger.error("No data loaded")
            
    def clean_data(self):
        """Clean and validate campaign data"""
        logger.info("Cleaning data...")
        
        df = self.raw_data.copy()
        
        # Standardize column names
        df.columns = df.columns.str.lower().str.strip()
        
        # Remove rows without client ID
        initial_count = len(df)
        df = df.dropna(subset=['client_id'])
        removed = initial_count - len(df)
        if removed > 0:
            logger.info(f"Removed {removed} rows without client_id")
        
        # Convert numeric columns
        numeric_cols = ['revenue', 'impressions', 'clicks', 'spend']
        for col in numeric_cols:
            if col in df.columns:
                df[col] = pd.to_numeric(
                    df[col].astype(str).str.replace('[$,]', '', regex=True),
                    errors='coerce'
                )
                df[col] = df[col].fillna(0)
        
        # Convert date if present
        if 'date' in df.columns:
            df['date'] = pd.to_datetime(df['date'], errors='coerce')
            df['year_month'] = df['date'].dt.to_period('M').astype(str)
        
        self.raw_data = df
        logger.info(f"Data cleaned: {len(df)} campaigns")
        
    def calculate_kpis(self):
        """Calculate key performance indicators"""
        logger.info("Calculating KPIs...")
        
        df = self.raw_data
        
        # Client-level KPIs
        client_kpis = df.groupby('client_id').agg({
            'revenue': 'sum',
            'impressions': 'sum',
            'clicks': 'sum',
            'spend': 'sum',
            'campaign_id': 'count'
        }).reset_index()
        
        client_kpis.columns = ['client_id', 'total_revenue', 'total_impressions',
                               'total_clicks', 'total_spend', 'num_campaigns']
        
        # Calculate derived metrics
        client_kpis['roi'] = (
            (client_kpis['total_revenue'] - client_kpis['total_spend']) / 
            client_kpis['total_spend'] * 100
        ).round(2)
        
        client_kpis['ctr'] = (
            client_kpis['total_clicks'] / client_kpis['total_impressions'] * 100
        ).round(4)
        
        client_kpis['avg_revenue_per_campaign'] = (
            client_kpis['total_revenue'] / client_kpis['num_campaigns']
        ).round(2)
        
        # Handle infinities and NaN
        client_kpis = client_kpis.replace([np.inf, -np.inf], np.nan)
        client_kpis = client_kpis.fillna(0)
        
        # Round revenue columns
        for col in ['total_revenue', 'total_spend', 'avg_revenue_per_campaign']:
            if col in client_kpis.columns:
                client_kpis[col] = client_kpis[col].round(2)
        
        self.kpi_summary = client_kpis.sort_values('total_revenue', ascending=False)
        
        # Top performing campaigns
        self.top_campaigns = df.nlargest(10, 'revenue')[[
            'campaign_id', 'client_id', 'campaign_name', 'revenue', 
            'impressions', 'clicks'
        ]].copy() if 'campaign_name' in df.columns else df.nlargest(10, 'revenue')[[
            'campaign_id', 'client_id', 'revenue', 'impressions', 'clicks'
        ]].copy()
        
        logger.info("KPI calculation complete")
        
    def generate_excel_report(self, output_dir='reports'):
        """Generate formatted Excel report"""
        logger.info("Generating Excel report...")
        
        output_path = Path(output_dir)
        output_path.mkdir(exist_ok=True)
        
        timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
        filename = output_path / f'KPI_Report_{timestamp}.xlsx'
        
        # Create Excel writer
        with pd.ExcelWriter(filename, engine='openpyxl') as writer:
            # Executive Summary
            exec_summary = pd.DataFrame({
                'Metric': [
                    'Total Revenue',
                    'Total Spend',
                    'Net Profit',
                    'Average ROI',
                    'Total Impressions',
                    'Total Clicks',
                    'Average CTR',
                    'Number of Clients',
                    'Total Campaigns',
                    'Report Date'
                ],
                'Value': [
                    f"${self.kpi_summary['total_revenue'].sum():,.2f}",
                    f"${self.kpi_summary['total_spend'].sum():,.2f}",
                    f"${(self.kpi_summary['total_revenue'].sum() - self.kpi_summary['total_spend'].sum()):,.2f}",
                    f"{self.kpi_summary['roi'].mean():.2f}%",
                    f"{self.kpi_summary['total_impressions'].sum():,.0f}",
                    f"{self.kpi_summary['total_clicks'].sum():,.0f}",
                    f"{(self.kpi_summary['total_clicks'].sum() / self.kpi_summary['total_impressions'].sum() * 100):.2f}%",
                    len(self.kpi_summary),
                    self.kpi_summary['num_campaigns'].sum(),
                    datetime.now().strftime('%Y-%m-%d %H:%M')
                ]
            })
            exec_summary.to_excel(writer, sheet_name='Executive Summary', index=False)
            
            # Client KPIs
            self.kpi_summary.to_excel(writer, sheet_name='Client KPIs', index=False)
            
            # Top Campaigns
            self.top_campaigns.to_excel(writer, sheet_name='Top Campaigns', index=False)
            
            # Raw Data
            self.raw_data.to_excel(writer, sheet_name='Raw Data', index=False)
        
        # Format the workbook
        self._format_workbook(filename)
        
        logger.info(f"Excel report saved: {filename}")
        return filename
        
    def _format_workbook(self, filename):
        """Apply formatting to Excel workbook"""
        wb = load_workbook(filename)
        
        # Format each sheet
        for sheet_name in wb.sheetnames:
            ws = wb[sheet_name]
            
            # Header formatting
            header_fill = PatternFill(start_color='366092', end_color='366092', fill_type='solid')
            header_font = Font(color='FFFFFF', bold=True, size=11)
            border = Border(
                left=Side(style='thin'),
                right=Side(style='thin'),
                top=Side(style='thin'),
                bottom=Side(style='thin')
            )
            
            # Format header row
            for cell in ws[1]:
                cell.fill = header_fill
                cell.font = header_font
                cell.alignment = Alignment(horizontal='center', vertical='center')
                cell.border = border
            
            # Auto-size columns
            for column in ws.columns:
                max_length = 0
                column_letter = get_column_letter(column[0].column)
                
                for cell in column:
                    try:
                        if len(str(cell.value)) > max_length:
                            max_length = len(str(cell.value))
                    except:
                        pass
                        
                adjusted_width = min(max_length + 2, 50)
                ws.column_dimensions[column_letter].width = adjusted_width
            
            # Freeze header row
            ws.freeze_panes = 'A2'
        
        wb.save(filename)
        
    def generate_csv_summary(self, output_dir='reports'):
        """Generate CSV summary for easy sharing"""
        logger.info("Generating CSV summary...")
        
        output_path = Path(output_dir)
        output_path.mkdir(exist_ok=True)
        
        timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
        filename = output_path / f'KPI_Summary_{timestamp}.csv'
        
        self.kpi_summary.to_csv(filename, index=False)
        logger.info(f"CSV summary saved: {filename}")
        
    def run_report(self, file_paths, export_csv=True):
        """
        Run complete reporting pipeline
        
        Args:
            file_paths: Campaign data CSV file path(s)
            export_csv: Whether to also export CSV summary
        """
        logger.info("=" * 60)
        logger.info("KPI REPORT GENERATION STARTED")
        logger.info("=" * 60)
        
        self.load_data(file_paths)
        self.clean_data()
        self.calculate_kpis()
        
        excel_file = self.generate_excel_report()
        
        if export_csv:
            self.generate_csv_summary()
        
        logger.info("=" * 60)
        logger.info("REPORT GENERATION COMPLETED")
        logger.info("=" * 60)
        
        return excel_file


# Example usage
if __name__ == "__main__":
    # Initialize report generator
    reporter = KPIReportGenerator()
    
    # Run report
    # reporter.run_report(['campaign_data.csv'])
    
    print("KPI Report Generator ready to use!")
    print("\nQuick Start:")
    print("1. reporter = KPIReportGenerator()")
    print("2. reporter.run_report(['campaign_data.csv'])")
    print("\nThe system will generate:")
    print("  - Excel report with multiple sheets")
    print("  - CSV summary for quick sharing")
    print("  - Formatted charts and KPIs")