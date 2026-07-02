"""
Data analysis service using pandas
"""
import pandas as pd
from typing import Dict, List, Any
import io

class SalesAnalyzer:
    """Service for analyzing sales data"""
    
    def __init__(self, csv_content: bytes):
        """Initialize analyzer with CSV content"""
        self.df = pd.read_csv(io.BytesIO(csv_content))
        self._clean_data()
    
    def _clean_data(self):
        """Clean and prepare data"""
        # Convert date column if exists
        if 'Date' in self.df.columns:
            self.df['Date'] = pd.to_datetime(self.df['Date'], errors='coerce')
        
        # Ensure numeric columns
        numeric_columns = ['Sales', 'Rating', 'Quantity', 'Unit price']
        for col in numeric_columns:
            if col in self.df.columns:
                self.df[col] = pd.to_numeric(self.df[col], errors='coerce')
    
    def get_total_revenue(self) -> float:
        """Calculate total revenue"""
        return float(self.df['Sales'].sum()) if 'Sales' in self.df.columns else 0.0
    
    def get_total_transactions(self) -> int:
        """Get total number of transactions"""
        return int(len(self.df))
    
    def get_average_rating(self) -> float:
        """Calculate average rating"""
        if 'Rating' in self.df.columns:
            return float(self.df['Rating'].mean())
        return 0.0
    
    def get_sales_by_city(self) -> Dict[str, float]:
        """Calculate sales by city"""
        if 'City' not in self.df.columns or 'Sales' not in self.df.columns:
            return {}
        
        sales_by_city = self.df.groupby('City')['Sales'].sum()
        return sales_by_city.to_dict()
    
    def get_sales_by_product_line(self) -> Dict[str, float]:
        """Calculate sales by product line"""
        if 'Product line' not in self.df.columns or 'Sales' not in self.df.columns:
            return {}
        
        sales_by_product = self.df.groupby('Product line')['Sales'].sum()
        return sales_by_product.to_dict()
    
    def get_payment_methods_distribution(self) -> Dict[str, int]:
        """Get distribution of payment methods"""
        if 'Payment' not in self.df.columns:
            return {}
        
        payment_counts = self.df['Payment'].value_counts()
        return payment_counts.to_dict()
    
    def get_dataset_preview(self, rows: int = 10) -> List[Dict[str, Any]]:
        """Get preview of dataset"""
        preview_df = self.df.head(rows)
        
        # Convert datetime columns to string for JSON serialization
        for col in preview_df.columns:
            if pd.api.types.is_datetime64_any_dtype(preview_df[col]):
                preview_df[col] = preview_df[col].astype(str)
        
        return preview_df.to_dict('records')
    
    def get_dataset_info(self) -> Dict[str, Any]:
        """Get dataset information"""
        return {
            "total_rows": int(len(self.df)),
            "total_columns": int(len(self.df.columns)),
            "columns": list(self.df.columns),
            "missing_values": self.df.isnull().sum().to_dict()
        }
    
    def analyze_all(self) -> Dict[str, Any]:
        """Run all analysis and return results"""
        return {
            "total_revenue": self.get_total_revenue(),
            "total_transactions": self.get_total_transactions(),
            "average_rating": self.get_average_rating(),
            "sales_by_city": self.get_sales_by_city(),
            "sales_by_product_line": self.get_sales_by_product_line(),
            "payment_methods": self.get_payment_methods_distribution(),
            "dataset_preview": self.get_dataset_preview(),
            "dataset_info": self.get_dataset_info()
        }
