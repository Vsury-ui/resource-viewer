from flask import Flask, render_template, request, jsonify
import pandas as pd
from datetime import datetime
import json

app = Flask(__name__)

def parse_date(date_str):
    """Parse date in DD-MMM-YY format"""
    try:
        return datetime.strptime(date_str, '%d-%b-%y')
    except:
        try:
            return datetime.strptime(date_str, '%Y-%m-%d')
        except:
            return None

def calculate_resource_availability(df):
    """Calculate when each resource will be free"""
    availability = {}
    for resource in df['Team Member'].unique():
        resource_data = df[df['Team Member'] == resource]
        max_end_date = resource_data['End Date'].max()
        availability[resource] = max_end_date.strftime('%d-%b-%Y')
    return availability

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/upload', methods=['POST'])
def upload_file():
    try:
        if 'file' not in request.files:
            return jsonify({'error': 'No file uploaded'}), 400
        
        file = request.files['file']
        if file.filename == '':
            return jsonify({'error': 'No file selected'}), 400
        
        if not file.filename.endswith('.csv'):
            return jsonify({'error': 'Please upload a CSV file'}), 400
        
        # Read CSV file
        df = pd.read_csv(file)
        
        # Clean column names (remove extra spaces)
        df.columns = df.columns.str.strip()
        
        # Parse dates
        df['Start Date'] = df['Start Date'].apply(parse_date)
        df['End Date'] = df['End Date'].apply(parse_date)
        
        # Remove rows with invalid dates
        df = df.dropna(subset=['Start Date', 'End Date'])
        
        # Calculate resource availability
        availability = calculate_resource_availability(df)
        
        # Prepare data for Gantt chart
        gantt_data = []
        for _, row in df.iterrows():
            gantt_data.append({
                'project': row['Project'],
                'resource': row['Team Member'],
                'start': row['Start Date'].strftime('%Y-%m-%d'),
                'end': row['End Date'].strftime('%Y-%m-%d'),
                'task_label': row.get('Task Label', f"{row['Team Member']} – {row['Project']}")
            })
        
        return jsonify({
            'success': True,
            'data': gantt_data,
            'availability': availability
        })
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    app.run(debug=True, port=5000)
