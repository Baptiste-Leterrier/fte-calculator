# CISO FTE Estimator

A comprehensive web application for estimating, costing, and reporting on CISO team FTE (Full-Time Equivalent) requirements.

## Features

- **Function/Service Catalog**: Track current and future security functions with weekly hour requirements
- **Team Member Management**: Manage team members with performance multipliers (athletes, average, poor performers)
- **Real-time Analytics**: Visual dashboard with charts showing FTE needs and deficits
- **Data Persistence**: Save and load data as JSON files for easy backup and restore
- **Import/Export**: Export data to JSON for sharing or backup
- **Executive Reports**: Generate professional PDF reports with recommendations
- **Beautiful UI**: Modern, gradient-based interface with responsive design

## Installation

1. Install Python dependencies:
```bash
pip install -r requirements.txt
```

2. Run the application:
```bash
python app.py
```

3. Open your browser to:
```
http://localhost:5000
```

## Usage

### 1. Organization Setup
- Enter your organization name
- Set current FTE count
- Input average annual salary for cost calculations

### 2. Add Functions/Services
- Enter function name (e.g., "Incident Response", "Vulnerability Management")
- Specify weekly hours required
- Mark as current or future function

### 3. Add Team Members
- Add team member names and roles
- Set performance multipliers:
  - **Athletes**: 2.0-3.0 (high performers who do work of multiple people)
  - **Average**: 1.0 (standard performers)
  - **Poor Performers**: 0.25-0.5 (below average)

### 4. View Analytics
The dashboard automatically calculates:
- Current and future weekly hours required
- Current and future FTE needs
- Effective FTE (adjusted for team performance)
- Current and future deficits/surplus

### 5. Generate Reports
- Click "Generate PDF Report" to create an executive summary
- Reports include all functions, team analysis, and hiring recommendations

### 6. Save/Load Data
- Save your current analysis to JSON files
- Load previous analyses
- Export/import data for sharing

## Calculations

### FTE Need Calculation
```
FTE Need = Total Weekly Hours / 40 hours per week
```

### Effective FTE Calculation
```
Effective FTE = Sum of (Team Member Performance Multipliers)
```

### Deficit Calculation
```
Current Deficit = Current FTE Need - Effective FTE
Future Deficit = Future FTE Need - Effective FTE
```

## Data Storage

All data is stored locally in the `data/` directory as JSON files. You can:
- Backup the entire `data/` folder
- Share specific JSON files with colleagues
- Version control your analyses

## Use Cases

1. **Building a Business Case**: Demonstrate FTE requirements to leadership with concrete data
2. **Budget Planning**: Calculate costs for additional hires
3. **Function Prioritization**: Decide which functions to keep/outsource based on resource constraints
4. **Team Assessment**: Evaluate current team capacity and identify performance gaps
5. **Growth Planning**: Model future state scenarios with new functions

## Based On

This tool implements the FTE estimation methodology described in CISO leadership best practices, focusing on:
- Function-based capacity planning
- Performance-adjusted team analysis
- Data-driven hiring decisions
- Alternatives analysis (hire vs. outsource)

## Technical Details

- **Backend**: Flask (Python)
- **Frontend**: Vanilla JavaScript, HTML5, CSS3
- **Charts**: Chart.js
- **PDF Generation**: jsPDF
- **Data Format**: JSON

## Security Note

This is a local application with no authentication required. It's designed to run on your local machine. Do not expose it to the internet without adding proper security measures.

## License

Free to use for CISO teams and security leaders.
