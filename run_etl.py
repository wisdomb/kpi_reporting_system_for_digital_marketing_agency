from report.generate_report import KPIReportGenerator

# Basic usage
reports = KPIReportGenerator()
reports.run_report('campaign_data.csv')

# Multiple files
reports.run_report(['google_ads.csv', 'facebook_ads.csv', 'linkedin_ads.csv'])