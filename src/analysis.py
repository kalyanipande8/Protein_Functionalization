import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

def load_data(filepath):
    """Loads the dataset from the specified filepath."""
    try:
        df = pd.read_csv(filepath)
        print(f"Successfully loaded data from {filepath}")
        return df
    except FileNotFoundError:
        print(f"Error: File not found at {filepath}")
        return None

def analyze_platforms(df):
    """Performs basic analysis on the protein engineering platforms."""
    print("\n--- Data Summary ---")
    print(df.describe())
    
    print("\n--- Average Efficiency by Methodology ---")
    efficiency_by_method = df.groupby('Methodology')['Efficiency'].mean().sort_values(ascending=False)
    print(efficiency_by_method)
    
    return efficiency_by_method

def generate_plots(df, output_dir):
    """Generates and saves plots."""
    if not os.path.exists(output_dir):
        os.makedirs(output_dir)
        
    plt.figure(figsize=(10, 6))
    sns.barplot(x='Methodology', y='Efficiency', data=df)
    plt.title('Efficiency of Protein Engineering Platforms')
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.savefig(os.path.join(output_dir, 'efficiency_by_methodology.png'))
    print(f"\nPlot saved to {output_dir}/efficiency_by_methodology.png")

def main():
    # Define paths
    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    data_path = os.path.join(base_dir, 'data', 'raw', 'platforms_data.csv')
    reports_dir = os.path.join(base_dir, 'reports')
    
    # Load data
    df = load_data(data_path)
    
    if df is not None:
        # Analyze data
        analyze_platforms(df)
        
        # Generate plots
        generate_plots(df, reports_dir)
        
        # Save processed summary
        summary_path = os.path.join(base_dir, 'data', 'processed', 'platform_summary.csv')
        df.groupby('Methodology').mean(numeric_only=True).to_csv(summary_path)
        print(f"Summary data saved to {summary_path}")

if __name__ == "__main__":
    main()
