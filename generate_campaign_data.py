"""
Generate sample marketing campaign data for KPI reporting
"""

import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import random

def generate_campaign_data(num_campaigns=300):
    """Generate realistic campaign performance data"""
    
    clients = [f'CLIENT_{str(i).zfill(3)}' for i in range(1, 21)]  # 20 clients
    
    campaign_types = ['Search', 'Display', 'Social', 'Video', 'Shopping']
    platforms = ['Google Ads', 'Facebook', 'Instagram', 'LinkedIn', 'TikTok']
    
    data = []
    
    for i in range(num_campaigns):
        client = random.choice(clients)
        campaign_type = random.choice(campaign_types)
        platform = random.choice(platforms)
        
        # Generate realistic metrics
        impressions = random.randint(1000, 500000)
        ctr = random.uniform(0.5, 8.0)  # Click-through rate %
        clicks = int(impressions * (ctr / 100))
        
        # Spend based on clicks
        cpc = random.uniform(0.50, 15.0)  # Cost per click
        spend = round(clicks * cpc, 2)
        
        # Revenue with some campaigns being more profitable
        conversion_rate = random.uniform(1, 15)  # % of clicks that convert
        conversions = int(clicks * (conversion_rate / 100))
        avg_order_value = random.uniform(50, 500)
        revenue = round(conversions * avg_order_value, 2)
        
        # Random date in last 3 months
        days_ago = random.randint(0, 90)
        date = datetime.now() - timedelta(days=days_ago)
        
        # Occasionally add missing data
        if random.random() < 0.02:  # 2% missing client
            client = None
        if random.random() < 0.03:  # 3% missing revenue
            revenue = None
            
        data.append({
            'campaign_id': f'CMP_{str(i+1).zfill(5)}',
            'client_id': client,
            'campaign_name': f'{campaign_type} - {platform} - {date.strftime("%b%Y")}',
            'platform': platform,
            'campaign_type': campaign_type,
            'date': date.strftime('%Y-%m-%d'),
            'impressions': impressions,
            'clicks': clicks,
            'spend': spend,
            'revenue': revenue
        })
    
    return pd.DataFrame(data)


def generate_sample_files():
    """Generate sample campaign CSV files"""
    
    print("Generating campaign data...")
    
    # Generate main campaign file
    campaigns = generate_campaign_data(300)
    campaigns.to_csv('campaign_data.csv', index=False)
    
    print(f"\n✓ Generated campaign_data.csv with {len(campaigns)} campaigns")
    print(f"  - Clients: {campaigns['client_id'].nunique()}")
    print(f"  - Total Revenue: ${campaigns['revenue'].sum():,.2f}")
    print(f"  - Total Spend: ${campaigns['spend'].sum():,.2f}")
    print(f"  - Date Range: {campaigns['date'].min()} to {campaigns['date'].max()}")
    
    print("\nRun the KPI report with:")
    print("  python report/generate_report.py")


if __name__ == "__main__":
    generate_sample_files()