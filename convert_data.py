"""
Script to convert Excel book data to CSV format
Run this before starting the backend server
"""

import pandas as pd
from pathlib import Path

def convert_excel_to_csv():
    """Convert Excel file to CSV for the backend"""
    
    # Find the Excel file
    excel_file = Path(__file__).parent / "Library Book title List 2025-26 .xlsx"
    
    if not excel_file.exists():
        print(f"❌ Excel file not found: {excel_file}")
        return False
    
    try:
        print(f"📖 Reading Excel file: {excel_file}")
        df = pd.read_excel(excel_file)
        
        print(f"✅ Found {len(df)} books")
        print(f"Columns: {list(df.columns)}")
        
        # Clean column names
        df.columns = [col.lower().strip().replace(' ', '_') for col in df.columns]
        
        # Remove S.No or similar index columns
        df = df.drop([col for col in df.columns if 'no' in col.lower() or 's_' in col.lower()], axis=1, errors='ignore')
        
        # Standardize required columns
        required_cols = ['title', 'author', 'category', 'keywords', 'availability', 'shelf_number']
        
        for col in required_cols:
            if col not in df.columns:
                # Try to find similar column
                matching = [c for c in df.columns if col in c.lower()]
                if matching:
                    df.rename(columns={matching[0]: col}, inplace=True)
                else:
                    # Add default value
                    if col == 'keywords':
                        df[col] = ''
                    elif col == 'availability':
                        df[col] = 'Yes'
                    else:
                        df[col] = 'Unknown'
        
        # Add ID column
        df.insert(0, 'id', [f"B{i+1:04d}" for i in range(len(df))])
        
        # Convert to CSV
        csv_file = Path(__file__).parent / "backend" / "dataset" / "books.csv"
        csv_file.parent.mkdir(parents=True, exist_ok=True)
        
        df.to_csv(csv_file, index=False, encoding='utf-8')
        
        print(f"✅ Successfully converted to CSV: {csv_file}")
        print(f"📊 Total books: {len(df)}")
        print(f"📋 Columns: {', '.join(df.columns.tolist())}")
        
        # Show sample
        print("\n📚 Sample books:")
        print(df.head(3).to_string())
        
        return True
        
    except Exception as e:
        print(f"❌ Error converting file: {e}")
        return False

if __name__ == "__main__":
    convert_excel_to_csv()
