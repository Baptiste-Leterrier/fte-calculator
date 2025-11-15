# API Examples and Usage Guide

This document provides practical examples of using the FTE Calculator API.

## Table of Contents
- [Basic Setup](#basic-setup)
- [Function Templates](#function-templates)
- [Benchmarking](#benchmarking)
- [Cost Analysis](#cost-analysis)
- [Risk Assessment](#risk-assessment)
- [Scenario Planning](#scenario-planning)
- [Skills Management](#skills-management)
- [ROI Analysis](#roi-analysis)
- [Export Functions](#export-functions)

## Basic Setup

### Setting Organization Details

```bash
curl -X POST http://localhost:5000/api/organization \
  -H "Content-Type: application/json" \
  -d '{
    "organization": "Acme Corporation",
    "current_ftes": 8,
    "hourly_rate": 100
  }'
```

Extended setup with new fields:

```bash
curl -X POST http://localhost:5000/api/organization \
  -H "Content-Type: application/json" \
  -d '{
    "organization": "Acme Corporation",
    "current_ftes": 8,
    "organization_size": 1200,
    "industry": "technology",
    "annual_salary": 75000
  }'
```

### Adding Functions Manually

```bash
curl -X POST http://localhost:5000/api/function \
  -H "Content-Type: application/json" \
  -d '{
    "name": "Security Monitoring (SOC)",
    "weekly_hours": 40,
    "is_future": false
  }'
```

### Adding Team Members

```bash
curl -X POST http://localhost:5000/api/team-member \
  -H "Content-Type: application/json" \
  -d '{
    "name": "John Doe",
    "role": "Senior Security Engineer",
    "performance_multiplier": 1.5
  }'
```

## Function Templates

### List Available Templates

```bash
curl http://localhost:5000/api/templates/functions
```

Response:
```json
{
  "source": "NIST Cybersecurity Framework, ISO 27001, CIS Controls",
  "templates": {
    "Governance and Strategy": {
      "Security Strategy and Planning": 10,
      "Security Policy Management": 8,
      "Risk Management": 20,
      "Metrics and Reporting": 10,
      "Third-Party Risk Management": 15
    },
    "Security Operations": {
      "Security Monitoring (SOC)": 40,
      "Incident Detection and Analysis": 20,
      "Incident Response": 15,
      "Threat Intelligence": 10,
      "Security Tool Management": 10,
      "Log Management": 8
    }
    // ... more categories
  }
}
```

### Apply a Template Category

Add all functions from "Security Operations" category:

```bash
curl -X POST http://localhost:5000/api/templates/apply \
  -H "Content-Type: application/json" \
  -d '{
    "category": "Security Operations",
    "is_future": false
  }'
```

This adds:
- Security Monitoring (SOC): 40 hours
- Incident Detection and Analysis: 20 hours
- Incident Response: 15 hours
- Threat Intelligence: 10 hours
- Security Tool Management: 10 hours
- Log Management: 8 hours

## Benchmarking

### Get Salary Benchmarks

```bash
curl http://localhost:5000/api/benchmarks/salary
```

Response includes salary ranges for all security roles:
```json
{
  "source": "Multiple sources - INSEE, industry reports",
  "last_updated": "2025-11-15T...",
  "benchmarks": {
    "security_analyst": {
      "junior": {"min": 35000, "avg": 40000, "max": 45000},
      "mid": {"min": 45000, "avg": 55000, "max": 65000},
      "senior": {"min": 65000, "avg": 75000, "max": 90000}
    },
    "ciso": {
      "junior": {"min": 80000, "avg": 95000, "max": 110000},
      "mid": {"min": 110000, "avg": 130000, "max": 150000},
      "senior": {"min": 150000, "avg": 180000, "max": 220000}
    }
    // ... more roles
  },
  "outsourcing_rates": {
    "soc_services": {"hourly": 80, "daily": 600, "monthly": 12000},
    "penetration_testing": {"hourly": 150, "daily": 1200},
    "security_consulting": {"hourly": 200, "daily": 1500, "monthly": 25000}
  }
}
```

### Get Industry Benchmarks

Get benchmarks for a specific industry:

```bash
curl http://localhost:5000/api/benchmarks/industry?industry=financial_services
```

Response:
```json
{
  "source": "Industry surveys and reports",
  "benchmarks": {
    "financial_services": {
      "employees_per_security_fte": 100,
      "security_budget_percentage": 12.0,
      "average_team_size": 15,
      "typical_functions": [
        "Identity and Access Management",
        "Security Operations Center",
        "Threat Intelligence",
        "Incident Response",
        "Security Architecture",
        "Compliance and Audit",
        "Application Security",
        "Fraud Detection"
      ]
    }
  }
}
```

### Compare Your Organization to Industry

```bash
curl http://localhost:5000/api/benchmarks/comparison
```

Requirements:
- `organization_size` must be set
- `current_ftes` must be set

Response:
```json
{
  "organization_size": 1200,
  "current_security_ftes": 8,
  "comparisons": {
    "financial_services": {
      "recommended_ftes": 12.0,
      "current_ftes": 8,
      "gap": -4.0,
      "gap_percentage": -33.33,
      "status": "understaffed",
      "employees_per_security_fte": 100
    },
    "technology": {
      "recommended_ftes": 15.0,
      "current_ftes": 8,
      "gap": -7.0,
      "gap_percentage": -46.67,
      "status": "understaffed",
      "employees_per_security_fte": 80
    }
    // ... other industries
  }
}
```

## Cost Analysis

### Get Detailed Cost Breakdown

```bash
curl http://localhost:5000/api/cost-analysis
```

First, add some outsourcing services:

```bash
# Add SOC outsourcing
curl -X POST http://localhost:5000/api/outsourcing \
  -H "Content-Type: application/json" \
  -d '{
    "service_name": "24/7 SOC Monitoring",
    "hours_per_week": 40,
    "hourly_rate": 80,
    "description": "Managed SOC service with 24/7 coverage"
  }'

# Add penetration testing
curl -X POST http://localhost:5000/api/outsourcing \
  -H "Content-Type: application/json" \
  -d '{
    "service_name": "Quarterly Penetration Testing",
    "hours_per_week": 10,
    "hourly_rate": 150,
    "description": "Quarterly application and infrastructure testing"
  }'
```

Then get cost analysis:

```bash
curl http://localhost:5000/api/cost-analysis
```

Response:
```json
{
  "internal": {
    "ftes": 8,
    "base_salary": 560000,
    "with_benefits": 728000,
    "with_overhead": 837200,
    "tools_cost": 40000,
    "training_cost": 24000,
    "total": 901200,
    "cost_per_fte": 112650
  },
  "outsourcing": {
    "breakdown": {
      "24/7 SOC Monitoring": {
        "hours_per_week": 40,
        "hourly_rate": 80,
        "weekly_cost": 3200,
        "annual_cost": 166400
      },
      "Quarterly Penetration Testing": {
        "hours_per_week": 10,
        "hourly_rate": 150,
        "weekly_cost": 1500,
        "annual_cost": 78000
      }
    },
    "total": 244400
  },
  "combined": {
    "total_annual_cost": 1145600,
    "internal_percentage": 78.67,
    "outsourcing_percentage": 21.33
  }
}
```

## Risk Assessment

### Set Critical Functions

Define which security functions are critical:

```bash
curl -X POST http://localhost:5000/api/critical-functions \
  -H "Content-Type: application/json" \
  -d '{
    "functions": [
      "Incident Response",
      "Security Monitoring (SOC)",
      "Vulnerability Management",
      "Identity and Access Management"
    ]
  }'
```

### Get Risk Assessment

```bash
curl http://localhost:5000/api/risk-assessment
```

Response:
```json
{
  "risk_level": "High",
  "risk_score": 3,
  "deficit_ftes": 4.5,
  "deficit_percentage": 28.13,
  "critical_functions": {
    "total": 4,
    "covered": 2,
    "gaps": [
      "Vulnerability Management",
      "Identity and Access Management"
    ],
    "coverage_percentage": 50.0
  },
  "identified_risks": [
    {
      "category": "Staffing",
      "description": "Team is understaffed by 4.5 FTEs (28.1%)",
      "impact": "High",
      "likelihood": "High"
    },
    {
      "category": "Critical Functions",
      "description": "Missing coverage for critical functions: Vulnerability Management, Identity and Access Management",
      "impact": "Critical",
      "likelihood": "High"
    },
    {
      "category": "Incident Response",
      "description": "Inadequate capacity for effective incident response",
      "impact": "Critical",
      "likelihood": "Medium"
    }
  ],
  "recommendations": [
    "Consider hiring 5 additional security personnel within 6 months",
    "Prioritize coverage for critical functions: Vulnerability Management, Identity and Access Management",
    "Consider outsourcing critical functions until internal capacity is built",
    "Implement automation and security tooling to increase team efficiency",
    "Review and prioritize security functions - consider deprioritizing lower-risk activities",
    "Develop cross-training program to improve team resilience"
  ]
}
```

## Scenario Planning

### Create Scenarios

#### Scenario 1: Current State

```bash
curl -X POST http://localhost:5000/api/scenario \
  -H "Content-Type: application/json" \
  -d '{
    "name": "Current State",
    "description": "Current team composition with 8 FTEs",
    "ftes": 8,
    "functions": [
      {"name": "SOC Operations", "weekly_hours": 40},
      {"name": "Incident Response", "weekly_hours": 20}
    ],
    "outsourcing": {}
  }'
```

#### Scenario 2: Hybrid Approach

```bash
curl -X POST http://localhost:5000/api/scenario \
  -H "Content-Type: application/json" \
  -d '{
    "name": "Hybrid Approach",
    "description": "10 internal FTEs + outsourced SOC",
    "ftes": 10,
    "functions": [
      {"name": "Incident Response", "weekly_hours": 20},
      {"name": "Security Architecture", "weekly_hours": 15}
    ],
    "outsourcing": {
      "SOC Monitoring": {
        "hours_per_week": 40,
        "hourly_rate": 80
      }
    }
  }'
```

#### Scenario 3: Fully Staffed

```bash
curl -X POST http://localhost:5000/api/scenario \
  -H "Content-Type: application/json" \
  -d '{
    "name": "Fully Staffed Internal Team",
    "description": "15 FTEs covering all functions internally",
    "ftes": 15,
    "functions": [
      {"name": "SOC Operations", "weekly_hours": 40},
      {"name": "Incident Response", "weekly_hours": 20},
      {"name": "Security Architecture", "weekly_hours": 15},
      {"name": "Vulnerability Management", "weekly_hours": 25}
    ],
    "outsourcing": {}
  }'
```

### Compare Scenarios

```bash
curl -X POST http://localhost:5000/api/scenarios/compare \
  -H "Content-Type: application/json" \
  -d '{
    "scenario_ids": [0, 1, 2]
  }'
```

Response:
```json
{
  "scenarios": [
    {
      "scenario": {
        "id": 0,
        "name": "Current State",
        "description": "Current team composition with 8 FTEs",
        "ftes": 8
      },
      "metrics": {
        "total_weekly_hours": 60,
        "fte_need": 1.5,
        "fte_provided": 8,
        "deficit": -6.5,
        "estimated_annual_cost": 560000,
        "functions_count": 2
      }
    },
    {
      "scenario": {
        "id": 1,
        "name": "Hybrid Approach",
        "ftes": 10
      },
      "metrics": {
        "total_weekly_hours": 35,
        "fte_need": 0.88,
        "fte_provided": 10,
        "deficit": -9.12,
        "estimated_annual_cost": 700000,
        "functions_count": 2
      }
    },
    {
      "scenario": {
        "id": 2,
        "name": "Fully Staffed Internal Team",
        "ftes": 15
      },
      "metrics": {
        "total_weekly_hours": 100,
        "fte_need": 2.5,
        "fte_provided": 15,
        "deficit": -12.5,
        "estimated_annual_cost": 1050000,
        "functions_count": 4
      }
    }
  ]
}
```

## Skills Management

### Add Skills to Team Members

```bash
# First, add a team member and note the ID
curl -X POST http://localhost:5000/api/team-member \
  -H "Content-Type: application/json" \
  -d '{
    "name": "Alice Smith",
    "role": "Security Engineer",
    "performance_multiplier": 1.5
  }'

# Then add skills for member ID 0
curl -X POST http://localhost:5000/api/skills/member \
  -H "Content-Type: application/json" \
  -d '{
    "member_id": 0,
    "skills": {
      "Python": "advanced",
      "SIEM": "expert",
      "Incident Response": "advanced",
      "Network Security": "intermediate",
      "Cloud Security": "intermediate"
    }
  }'
```

### Perform Skills Gap Analysis

```bash
curl -X POST http://localhost:5000/api/skills/gap-analysis \
  -H "Content-Type: application/json" \
  -d '{
    "required_skills": {
      "Python": "advanced",
      "SIEM": "expert",
      "Incident Response": "advanced",
      "Threat Hunting": "advanced",
      "Malware Analysis": "intermediate",
      "Cloud Security": "advanced"
    }
  }'
```

Response:
```json
{
  "gaps": {
    "Threat Hunting": {
      "required": "advanced",
      "current_best": "none",
      "gap": 3,
      "coverage_count": 0
    },
    "Malware Analysis": {
      "required": "intermediate",
      "current_best": "none",
      "gap": 2,
      "coverage_count": 0
    },
    "Cloud Security": {
      "required": "advanced",
      "current_best": "intermediate",
      "gap": 1,
      "coverage_count": 0
    }
  },
  "covered": {
    "Python": {
      "required": "advanced",
      "coverage_count": 1
    },
    "SIEM": {
      "required": "expert",
      "coverage_count": 1
    },
    "Incident Response": {
      "required": "advanced",
      "coverage_count": 1
    }
  },
  "total_skills_required": 6,
  "skills_with_gaps": 3,
  "coverage_percentage": 50.0
}
```

## ROI Analysis

### Calculate Security Investment ROI

```bash
curl -X POST http://localhost:5000/api/roi-analysis \
  -H "Content-Type: application/json" \
  -d '{
    "investment_amount": 840000,
    "prevented_incidents_per_year": 5,
    "average_incident_cost": 500000,
    "implementation_cost": 50000
  }'
```

Assumptions in this example:
- Annual cost for 12 FTEs @ $70k = $840,000
- Implementation cost (hiring, onboarding, tools): $50,000
- Expected to prevent 5 major incidents per year
- Average cost per incident: $500,000

Response:
```json
{
  "investment": {
    "annual_staffing_cost": 840000,
    "implementation_cost": 50000,
    "total_investment": 890000
  },
  "benefits": {
    "prevented_incidents_per_year": 5,
    "average_incident_cost": 500000,
    "annual_prevented_costs": 2500000
  },
  "roi": {
    "annual_roi_percentage": 186.52,
    "payback_period_years": 0.36,
    "net_annual_benefit": 1660000,
    "three_year_benefit": 4980000
  }
}
```

Interpretation:
- ROI: 186.52% annual return
- Payback period: 4.3 months
- Net benefit: $1.66M per year
- 3-year benefit: $4.98M

## Export Functions

### Export to CSV

```bash
curl http://localhost:5000/api/export/csv --output fte_export.csv
```

Creates a CSV file with:
- Organization information
- All functions with hours
- Team members with performance multipliers
- Summary calculations

### Export Detailed JSON

```bash
curl http://localhost:5000/api/export/detailed-json > detailed_export.json
```

Includes:
- Basic FTE calculator data
- All scenarios
- Skills matrix
- Risk assessments
- Summary calculations
- Timestamps

### Export Basic Data

```bash
curl http://localhost:5000/api/export > basic_export.json
```

Standard data export for backup/sharing.

## Complete Workflow Example

Here's a complete workflow from setup to analysis:

```bash
# 1. Set organization details
curl -X POST http://localhost:5000/api/organization \
  -H "Content-Type: application/json" \
  -d '{"organization": "TechCorp", "current_ftes": 8, "organization_size": 1200, "industry": "technology", "annual_salary": 75000}'

# 2. Apply Security Operations template
curl -X POST http://localhost:5000/api/templates/apply \
  -H "Content-Type: application/json" \
  -d '{"category": "Security Operations", "is_future": false}'

# 3. Apply Application Security template
curl -X POST http://localhost:5000/api/templates/apply \
  -H "Content-Type: application/json" \
  -d '{"category": "Application Security", "is_future": false}'

# 4. Add team members
curl -X POST http://localhost:5000/api/team-member \
  -H "Content-Type: application/json" \
  -d '{"name": "Alice Smith", "role": "Security Engineer", "performance_multiplier": 1.5}'

curl -X POST http://localhost:5000/api/team-member \
  -H "Content-Type: application/json" \
  -d '{"name": "Bob Jones", "role": "SOC Analyst", "performance_multiplier": 1.0}'

# 5. Set critical functions
curl -X POST http://localhost:5000/api/critical-functions \
  -H "Content-Type: application/json" \
  -d '{"functions": ["Security Monitoring (SOC)", "Incident Response", "Security Tool Management"]}'

# 6. Get summary
curl http://localhost:5000/api/summary

# 7. Get industry comparison
curl http://localhost:5000/api/benchmarks/comparison

# 8. Get risk assessment
curl http://localhost:5000/api/risk-assessment

# 9. Get cost analysis
curl http://localhost:5000/api/cost-analysis

# 10. Export detailed data
curl http://localhost:5000/api/export/detailed-json > complete_analysis.json
```

## Python Example

Here's a Python script to interact with the API:

```python
import requests
import json

BASE_URL = "http://localhost:5000"

# Setup organization
response = requests.post(f"{BASE_URL}/api/organization", json={
    "organization": "Acme Corp",
    "current_ftes": 8,
    "organization_size": 1500,
    "industry": "financial_services",
    "annual_salary": 80000
})

# Apply template
response = requests.post(f"{BASE_URL}/api/templates/apply", json={
    "category": "Security Operations",
    "is_future": False
})

# Get summary
summary = requests.get(f"{BASE_URL}/api/summary").json()
print(f"Current FTE Need: {summary['current_fte_need']}")
print(f"Deficit: {summary['current_deficit']}")

# Get industry comparison
comparison = requests.get(f"{BASE_URL}/api/benchmarks/comparison").json()
for industry, data in comparison['comparisons'].items():
    print(f"{industry}: {data['status']} by {data['gap']} FTEs")

# Get risk assessment
risk = requests.get(f"{BASE_URL}/api/risk-assessment").json()
print(f"Risk Level: {risk['risk_level']}")
print("Recommendations:")
for rec in risk['recommendations']:
    print(f"  - {rec}")

# Export to CSV
csv_response = requests.get(f"{BASE_URL}/api/export/csv")
with open('export.csv', 'wb') as f:
    f.write(csv_response.content)
```

## JavaScript Example (Node.js)

```javascript
const axios = require('axios');
const BASE_URL = 'http://localhost:5000';

async function analyzeSecurityTeam() {
  // Setup
  await axios.post(`${BASE_URL}/api/organization`, {
    organization: 'TechStartup',
    current_ftes: 5,
    organization_size: 800,
    industry: 'technology',
    annual_salary: 90000
  });

  // Apply templates
  await axios.post(`${BASE_URL}/api/templates/apply`, {
    category: 'Security Operations',
    is_future: false
  });

  // Get analysis
  const summary = await axios.get(`${BASE_URL}/api/summary`);
  const risk = await axios.get(`${BASE_URL}/api/risk-assessment`);
  const cost = await axios.get(`${BASE_URL}/api/cost-analysis`);

  console.log('Summary:', summary.data);
  console.log('Risk Level:', risk.data.risk_level);
  console.log('Total Annual Cost:', cost.data.combined.total_annual_cost);

  // Export
  const exported = await axios.get(`${BASE_URL}/api/export/detailed-json`);
  console.log('Export completed:', exported.data.exported_at);
}

analyzeSecurityTeam().catch(console.error);
```

## Tips and Best Practices

1. **Always set organization details first** before adding functions or analyzing
2. **Use templates** to quickly populate common security functions with realistic hour estimates
3. **Set critical functions** before running risk assessment for more accurate results
4. **Add outsourcing costs** to get complete cost comparisons
5. **Create multiple scenarios** to evaluate different staffing approaches
6. **Export regularly** to backup your analysis
7. **Use industry comparison** to justify staffing requests to leadership
8. **Document team member skills** for gap analysis and succession planning

## Error Handling

All endpoints return appropriate HTTP status codes:
- `200`: Success
- `400`: Bad request (missing required fields)
- `404`: Resource not found
- `500`: Server error

Example error response:
```json
{
  "success": false,
  "error": "Organization size not set"
}
```

Always check the `success` field in responses when present.
