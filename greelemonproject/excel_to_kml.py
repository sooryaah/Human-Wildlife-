import pandas as pd
import simplekml
import os

# Path to your Excel file
excel_path = os.path.join(os.path.dirname(__file__), 'input.xlsx')
# Output KML file path
kml_output_path = os.path.join(os.path.dirname(__file__), 'static', 'kml', 'sample.kml')

def excel_to_kml(excel_file, kml_file):
    # Read Excel file (assumes columns: Name, Latitude, Longitude)
    df = pd.read_excel(excel_file)
    kml = simplekml.Kml()
    for _, row in df.iterrows():
        name = row.get('Name', 'No Name')
        lat = row.get('Latitude')
        lon = row.get('Longitude')
        if pd.notnull(lat) and pd.notnull(lon):
            kml.newpoint(name=name, coords=[(lon, lat)])
    kml.save(kml_file)
    print(f"KML file created at: {kml_file}")

if __name__ == "__main__":
    excel_to_kml(excel_path, kml_output_path)
