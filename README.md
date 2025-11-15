# CISO FTE Estimator - Enhanced Edition

A comprehensive web application for estimating, costing, and reporting on CISO team FTE (Full-Time Equivalent) requirements with industry benchmarking, risk assessment, and advanced analytics.

## 🚀 New Enhanced Features

### 📊 Industry Benchmarking
- Compare your security team size against industry standards
- Benchmarks across 6 industries: Financial Services, Healthcare, Retail, Technology, Manufacturing, Public Sector
- Employee-to-security-FTE ratios
- Industry-specific function recommendations

### 💰 Salary Benchmarks & Cost Analysis
- Comprehensive salary benchmarks by role and seniority level
- 8 security roles covered: CISO, Security Architect, Security Engineer, SOC Analyst, Penetration Tester, etc.
- Junior, Mid, and Senior level ranges
- Outsourcing cost comparisons
- Detailed cost breakdown including:
  - Base salary
  - Benefits (30% multiplier)
  - Overhead (15% multiplier)
  - Tools and training costs
  - Internal vs. outsourcing cost analysis

### 🎯 Skills Matrix & Gap Analysis
- Track required skills for each security function
- Map team member skills and proficiency levels
- Automated skill gap identification
- Coverage percentage calculations
- Proficiency levels: Beginner, Intermediate, Advanced, Expert

### ⚠️ Risk Assessment
- Automated risk level calculation based on staffing
- Critical function coverage analysis
- Risk categories: Staffing, Critical Functions, Team Burnout, Incident Response
- Risk scores and recommendations
- Impact and likelihood assessments

### 📈 Scenario Planning
- Create multiple staffing scenarios
- Compare scenarios side-by-side
- Model different team compositions
- Evaluate outsourcing vs. hiring options

### 💵 ROI Analysis
- Calculate return on investment for security staffing
- Model prevented incidents and costs
- Payback period calculations
- Multi-year benefit projections

### 📤 Enhanced Export Capabilities
- CSV export for spreadsheet analysis
- Detailed JSON export with all enhanced data
- PDF reports (existing feature)
- Import/export for data sharing

### 📚 Security Function Templates
- Pre-built function catalogs based on industry frameworks
- NIST Cybersecurity Framework alignment
- ISO 27001 controls
- CIS Controls mapping
- 10 function categories with 45+ predefined functions
- One-click template application

## Core Features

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

## Usage Guide

### Basic Workflow

#### 1. Organization Setup
- Enter your organization name
- Set current FTE count
- Input total organization size (for benchmarking)
- Select your industry
- Input average annual salary for cost calculations

#### 2. Add Functions/Services

**Manual Entry:**
- Enter function name (e.g., "Incident Response", "Vulnerability Management")
- Specify weekly hours required
- Mark as current or future function

**Using Templates:**
```bash
# API call to apply a template category
POST /api/templates/apply
{
  "category": "Security Operations",
  "is_future": false
}
```

This automatically adds all functions from the template category with industry-standard hour allocations.

#### 3. Add Team Members
- Add team member names and roles
- Set performance multipliers:
  - **Athletes**: 2.0-3.0 (high performers who do work of multiple people)
  - **Average**: 1.0 (standard performers)
  - **Poor Performers**: 0.25-0.5 (below average)
- Optionally add skills for gap analysis

#### 4. View Analytics
The dashboard automatically calculates:
- Current and future weekly hours required
- Current and future FTE needs
- Effective FTE (adjusted for team performance)
- Current and future deficits/surplus
- Industry comparisons
- Risk assessments

### Advanced Features

#### Industry Benchmarking

Get industry-specific comparisons:
```bash
GET /api/benchmarks/comparison
```

Returns:
- Recommended FTEs for your organization size
- Current gap/surplus
- Industry averages
- Typical team sizes

#### Salary Benchmarks

Access comprehensive salary data:
```bash
GET /api/benchmarks/salary
```

Returns salary ranges (min/avg/max) for:
- Security Analyst (Junior/Mid/Senior)
- Security Engineer (Junior/Mid/Senior)
- Security Architect (Junior/Mid/Senior)
- CISO (Junior/Mid/Senior)
- SOC Analyst (Junior/Mid/Senior)
- Penetration Tester (Junior/Mid/Senior)
- Security Manager (Junior/Mid/Senior)
- Compliance Officer (Junior/Mid/Senior)

#### Cost Analysis

Get detailed cost breakdown:
```bash
GET /api/cost-analysis
```

Returns:
- Internal staffing costs (base, benefits, overhead, tools, training)
- Outsourcing costs by service
- Total combined costs
- Cost percentages (internal vs. outsourcing)

#### Risk Assessment

Automated risk evaluation:
```bash
GET /api/risk-assessment
```

Returns:
- Risk level (Low/Medium/High/Critical)
- Risk score (1-4)
- Deficit analysis
- Critical function coverage
- Identified risks with impact/likelihood
- Specific recommendations

#### Scenario Planning

Create and compare scenarios:

```bash
# Create scenario
POST /api/scenario
{
  "name": "Scenario A: All Internal",
  "description": "Fully staffed internal team",
  "ftes": 12,
  "functions": [...],
  "outsourcing": {}
}

# Compare scenarios
POST /api/scenarios/compare
{
  "scenario_ids": [0, 1, 2]
}
```

#### ROI Analysis

Calculate return on investment:
```bash
POST /api/roi-analysis
{
  "investment_amount": 840000,
  "prevented_incidents_per_year": 5,
  "average_incident_cost": 500000,
  "implementation_cost": 50000
}
```

Returns:
- Annual ROI percentage
- Payback period
- Net annual benefit
- Three-year benefit projection

#### Skills Gap Analysis

Identify skill gaps:
```bash
POST /api/skills/gap-analysis
{
  "required_skills": {
    "Python": "advanced",
    "SIEM": "expert",
    "Incident Response": "advanced",
    "Threat Hunting": "intermediate"
  }
}
```

Returns:
- Skills with gaps
- Coverage count per skill
- Overall coverage percentage
- Current best proficiency levels

### Export Options

#### CSV Export
```bash
GET /api/export/csv
```
Downloads a formatted CSV file with all data.

#### Detailed JSON Export
```bash
GET /api/export/detailed-json
```
Returns comprehensive JSON including:
- Basic FTE data
- Enhanced features data (scenarios, skills, risk assessments)
- Summary calculations
- Timestamp

#### Standard JSON Export
```bash
GET /api/export
```
Returns basic data in JSON format.

## API Reference

### Core Endpoints

| Endpoint | Method | Description |
|----------|--------|-------------|
| `/api/data` | GET | Get all basic data |
| `/api/summary` | GET | Get calculation summary |
| `/api/organization` | POST | Set organization details |
| `/api/function` | POST | Add security function |
| `/api/function/<id>` | DELETE | Remove function |
| `/api/team-member` | POST | Add team member |
| `/api/team-member/<id>` | DELETE | Remove team member |

### Enhanced Endpoints

| Endpoint | Method | Description |
|----------|--------|-------------|
| `/api/benchmarks/salary` | GET | Get salary benchmarks |
| `/api/benchmarks/industry` | GET | Get industry benchmarks |
| `/api/benchmarks/comparison` | GET | Get org comparison |
| `/api/templates/functions` | GET | Get function templates |
| `/api/templates/apply` | POST | Apply function template |
| `/api/cost-analysis` | GET | Get cost breakdown |
| `/api/risk-assessment` | GET | Get risk assessment |
| `/api/outsourcing` | POST | Add outsourced service |
| `/api/outsourcing/<name>` | DELETE | Remove outsourced service |
| `/api/critical-functions` | POST | Set critical functions |
| `/api/skills/member` | POST | Add member skills |
| `/api/skills/gap-analysis` | POST | Get skill gaps |
| `/api/scenario` | POST | Create scenario |
| `/api/scenarios` | GET | List scenarios |
| `/api/scenarios/compare` | POST | Compare scenarios |
| `/api/roi-analysis` | POST | Calculate ROI |
| `/api/export/csv` | GET | Export to CSV |
| `/api/export/detailed-json` | GET | Export detailed JSON |
| `/api/employment-stats` | GET | Get employment statistics |

## Data Integration

### Data Sources

The application integrates with public data sources to provide benchmarking:

#### data.gouv.fr Integration
- **Employment Statistics**: INSEE continuous employment survey data
- **Salary Data**: Public sector and private sector salary statistics
- **Industry Benchmarks**: Derived from multiple government datasets

**Note**: The current implementation includes cached/mock data based on industry research. For production use with live data from data.gouv.fr, specific dataset access would need to be configured with actual API endpoints.

### Included Benchmarks

The application includes benchmarks from:
- **Industry Surveys**: Security team sizing by sector
- **Salary Reports**: Compensation data by role and seniority
- **Framework Mappings**: NIST CSF, ISO 27001, CIS Controls
- **Function Templates**: 45+ predefined security functions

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

### Cost Calculations
```
Total Internal Cost = (Base Salary × 1.30 × 1.15) + Tools + Training
Benefits Multiplier = 1.30 (30% for healthcare, retirement, etc.)
Overhead Multiplier = 1.15 (15% for facilities, equipment)
Tools Cost = $5,000 per FTE annually
Training Cost = $3,000 per FTE annually
```

### Risk Score
```
Risk Score (1-4) based on:
- Deficit percentage (0%, 15%, 30%, >30%)
- Critical function coverage (<80% increases risk)
- Team burnout risk (deficit > 50% of current FTEs)
```

## Function Templates

### Available Categories

1. **Governance and Strategy**
   - Security Strategy and Planning (10h)
   - Security Policy Management (8h)
   - Risk Management (20h)
   - Metrics and Reporting (10h)
   - Third-Party Risk Management (15h)

2. **Identity and Access Management**
   - User Provisioning (15h)
   - Access Reviews (10h)
   - Privileged Access Management (10h)
   - Identity Governance (8h)
   - SSO Management (5h)

3. **Security Operations**
   - Security Monitoring/SOC (40h) - 24/7 coverage
   - Incident Detection (20h)
   - Incident Response (15h)
   - Threat Intelligence (10h)
   - Security Tool Management (10h)
   - Log Management (8h)

4. **Vulnerability Management**
   - Vulnerability Scanning (10h)
   - Vulnerability Assessment (15h)
   - Patch Management (20h)
   - Penetration Testing (10h)

5. **Application Security**
   - Secure Code Review (15h)
   - Security Testing (10h)
   - Security Requirements (8h)
   - DevSecOps Support (12h)

6. **Infrastructure Security**
   - Network Security (15h)
   - Endpoint Security (10h)
   - Cloud Security (15h)
   - Security Architecture (12h)
   - Configuration Management (8h)

7. **Compliance and Audit**
   - Compliance Management (20h)
   - Security Audits (10h)
   - Evidence Collection (8h)
   - Remediation Tracking (8h)

8. **Security Awareness**
   - Training Program Management (8h)
   - Phishing Simulations (5h)
   - Security Communications (5h)

9. **Data Protection**
   - Data Classification (8h)
   - Encryption Management (8h)
   - Data Loss Prevention (10h)
   - Privacy Management (12h)

10. **Business Continuity**
    - Disaster Recovery Planning (8h)
    - BC Testing (6h)
    - Backup Management (8h)

## Industry Benchmarks

### Employees per Security FTE

| Industry | Ratio | Typical Team Size | Budget % |
|----------|-------|-------------------|----------|
| Financial Services | 100:1 | 15 | 12% |
| Healthcare | 150:1 | 8 | 8% |
| Retail | 200:1 | 10 | 6% |
| Technology | 80:1 | 20 | 10% |
| Manufacturing | 250:1 | 6 | 5% |
| Public Sector | 180:1 | 12 | 7% |

## Use Cases

1. **Building a Business Case**: Demonstrate FTE requirements to leadership with industry-backed data
2. **Budget Planning**: Calculate detailed costs including benefits, overhead, and tools
3. **Hire vs. Outsource Decisions**: Compare costs and effectiveness of internal vs. external resources
4. **Compliance Planning**: Use templates aligned with frameworks (ISO 27001, NIST, CIS)
5. **Risk Management**: Identify and quantify risks from understaffing
6. **Skills Development**: Identify skill gaps and training needs
7. **Scenario Modeling**: Evaluate different team compositions and growth paths
8. **ROI Justification**: Calculate return on investment for security staffing
9. **Industry Comparison**: Benchmark against similar organizations

## Technical Details

### Architecture
- **Backend**: Flask 3.0 (Python)
- **Frontend**: Vanilla JavaScript, HTML5, CSS3
- **Charts**: Chart.js (via CDN)
- **PDF Generation**: jsPDF (via CDN)
- **Data Storage**: JSON files (local filesystem)
- **Export Formats**: JSON, CSV, PDF

### Project Structure
```
fte-calculator/
├── app.py                      # Main Flask application
├── data_integration.py         # External data integration service
├── enhanced_calculator.py      # Advanced features (skills, risk, scenarios)
├── requirements.txt            # Python dependencies
├── README.md                   # This file
├── templates/
│   └── index.html             # Frontend UI
├── data/                      # Saved JSON files
└── exports/                   # CSV and other exports
```

### Dependencies
- Flask 3.0.0
- Werkzeug 3.0.1
- Python 3.7+

All other libraries (Chart.js, jsPDF) are loaded via CDN.

## Data Storage

All data is stored locally in the `data/` directory as JSON files. Exports go to the `exports/` directory.

You can:
- Backup the entire `data/` folder
- Share specific JSON files with colleagues
- Version control your analyses
- Export to CSV for Excel/spreadsheet analysis

## Security Note

This is a local application with no authentication required. It's designed to run on your local machine or trusted internal network.

**Do not expose it to the internet without adding:**
- User authentication
- Session management
- Input validation
- HTTPS/TLS
- Rate limiting
- CORS configuration

## Data Privacy

All data is stored locally. No data is sent to external servers except:
- CDN resources for charting/PDF libraries (Chart.js, jsPDF)
- Optional: data.gouv.fr API calls for benchmarking data (not implemented in current version)

## Future Enhancements

Potential additions:
- Live data.gouv.fr API integration with actual endpoints
- Multi-user support with authentication
- Database backend (PostgreSQL/SQLite)
- Email report distribution
- Scheduled report generation
- API rate limiting and caching
- Integration with HR systems
- Budget tracking over time
- Historical trend analysis

## Contributing

This tool is designed for CISO teams and security leaders. Contributions and improvements are welcome.

## Based On

This tool implements FTE estimation methodology based on:
- NIST Cybersecurity Framework
- ISO 27001 security controls
- CIS Controls
- Industry surveys and reports
- CISO leadership best practices

## License

Free to use for CISO teams and security leaders.

## Support

For issues, questions, or enhancements, please refer to the API documentation and inline code comments.

---

**Version**: 2.0 - Enhanced Edition
**Last Updated**: 2025
