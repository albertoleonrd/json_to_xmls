import json
import os
import argparse
import pandas as pd
from typing import Dict, List, Any


def convert_json_to_xlsx(json_data: List[Dict[str, Any]], output_file: str) -> None:
    """Convert JSON data to XLSX format using pandas."""
    # Convert JSON to DataFrame
    df = pd.DataFrame(json_data)
    
    # Write DataFrame to Excel file
    with pd.ExcelWriter(output_file, engine='openpyxl') as writer:
        df.to_excel(writer, index=False, sheet_name='Data')
    
    print(f"Successfully converted to '{output_file}'")


def process_file(input_file: str, output_file: str = None) -> None:
    """Process a JSON file and convert it to XLSX."""
    # Determine output filename if not provided
    if output_file is None:
        base_name = os.path.splitext(input_file)[0]
        output_file = f"{base_name}.xlsx"
    
    try:
        # Read JSON data
        with open(input_file, 'r', encoding='utf-8') as f:
            json_data = json.load(f)
        
        # Convert to XLSX
        convert_json_to_xlsx(json_data, output_file)
        
    except json.JSONDecodeError:
        print(f"Error: '{input_file}' contains invalid JSON")
    except Exception as e:
        print(f"Error processing '{input_file}': {str(e)}")


def main():
    # Set up argument parser
    parser = argparse.ArgumentParser(description="Convert JSON files to XLSX format")
    parser.add_argument("input", help="Input JSON file or directory")
    parser.add_argument("-o", "--output", help="Output XLSX file or directory (optional)")
    
    args = parser.parse_args()
    
    # Check if input is a file or directory
    if os.path.isfile(args.input):
        # Process single file
        process_file(args.input, args.output)
    elif os.path.isdir(args.input):
        # Process all JSON files in directory
        output_dir = args.output if args.output else args.input
        
        if not os.path.exists(output_dir):
            os.makedirs(output_dir)
            
        for filename in os.listdir(args.input):
            if filename.endswith(".json"):
                input_path = os.path.join(args.input, filename)
                output_filename = os.path.splitext(filename)[0] + ".xlsx"
                output_path = os.path.join(output_dir, output_filename)
                
                process_file(input_path, output_path)
    else:
        print(f"Error: '{args.input}' is not a valid file or directory")


if __name__ == "__main__":
    main()