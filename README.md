# Resource Viewer Application

A web-based application to visualize resource allocation across projects with interactive Gantt charts.

## Features

- 📊 **Interactive Gantt Chart**: Visualize project timelines with projects on Y-axis and dates on X-axis
- 🎨 **Color-coded Resources**: Each team member is represented with a different color
- 📅 **Resource Availability**: See when each resource will be free
- 📁 **CSV Upload**: Easy data import via CSV file upload
- 🔄 **Real-time Visualization**: Instant chart generation after upload

## Installation

1. Install Python dependencies:
```bash
pip install -r requirements.txt
```

## Usage

1. Start the Flask application:
```bash
python app.py
```

2. Open your browser and navigate to:
```
http://localhost:5000
```

3. Upload your CSV file with the following format:

```csv
Team Member,Project,Start Date,End Date,Duration,Task Label
Alice,Project A,01-Dec-25,10-Dec-25,9,Alice – Project A
Alice,Project B,05-Dec-25,15-Dec-25,10,Alice – Project B
Bob,Project C,12-Dec-25,20-Dec-25,8,Bob – Project C
```

## CSV Format

Your CSV file should have the following columns:

- **Team Member**: Name of the resource/team member
- **Project**: Project name
- **Start Date**: Project start date (format: DD-MMM-YY or YYYY-MM-DD)
- **End Date**: Project end date (format: DD-MMM-YY or YYYY-MM-DD)
- **Duration**: Number of days (optional)
- **Task Label**: Label for the task (optional)

## Sample Data

A sample CSV file (`sample_data.csv`) is included in the project directory for testing.

## Features Explained

### Gantt Chart
- **Y-axis**: Shows project names
- **X-axis**: Shows dates
- **Bars**: Each bar represents a resource working on a project
- **Colors**: Different colors for different resources
- **Hover**: Hover over bars to see detailed information

### Resource Availability
- Shows when each resource will be available (after their last project ends)
- Displayed as cards above the Gantt chart
- Automatically calculated from the uploaded data

## Technology Stack

- **Backend**: Flask (Python)
- **Data Processing**: Pandas
- **Visualization**: Plotly.js
- **Frontend**: HTML5, CSS3, JavaScript
