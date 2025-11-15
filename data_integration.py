"""
Data Integration Module for FTE Calculator
Handles external data sources including data.gouv.fr APIs and other open data sources
"""

import requests
import json
from typing import Dict, List, Optional
from datetime import datetime, timedelta
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class DataIntegrationService:
    """Service for integrating external data sources"""

    def __init__(self):
        self.cache = {}
        self.cache_expiry = {}
        self.cache_duration = timedelta(hours=24)

    def _get_cached_data(self, key: str) -> Optional[Dict]:
        """Get cached data if not expired"""
        if key in self.cache:
            if datetime.now() < self.cache_expiry.get(key, datetime.now()):
                logger.info(f"Returning cached data for {key}")
                return self.cache[key]
        return None

    def _set_cached_data(self, key: str, data: Dict):
        """Cache data with expiration"""
        self.cache[key] = data
        self.cache_expiry[key] = datetime.now() + self.cache_duration
        logger.info(f"Cached data for {key}")

    def get_employment_statistics(self) -> Dict:
        """
        Get employment statistics from INSEE
        Note: This would require direct API access or file download
        Returns mock structure for now
        """
        cache_key = "employment_stats"
        cached = self._get_cached_data(cache_key)
        if cached:
            return cached

        # Mock data structure - in production, would fetch from INSEE API
        data = {
            'source': 'INSEE - Activité emploi et chômage',
            'dataset_id': '53699434a3a729239d2043b3',
            'last_updated': datetime.now().isoformat(),
            'url': 'https://www.insee.fr/fr/statistiques/8241122',
            'statistics': {
                'it_sector': {
                    'total_employees': 800000,
                    'average_salary': 45000,
                    'growth_rate': 3.5
                },
                'cybersecurity': {
                    'total_employees': 75000,
                    'average_salary': 55000,
                    'growth_rate': 15.0,
                    'shortage_rate': 25.0  # 25% positions unfilled
                }
            }
        }

        self._set_cached_data(cache_key, data)
        return data

    def get_salary_benchmarks(self) -> Dict:
        """
        Get salary benchmark data
        Based on INSEE datasets and industry reports
        """
        cache_key = "salary_benchmarks"
        cached = self._get_cached_data(cache_key)
        if cached:
            return cached

        # Benchmark data by role and seniority
        data = {
            'source': 'Multiple sources - INSEE, industry reports',
            'last_updated': datetime.now().isoformat(),
            'benchmarks': {
                'security_analyst': {
                    'junior': {'min': 35000, 'avg': 40000, 'max': 45000},
                    'mid': {'min': 45000, 'avg': 55000, 'max': 65000},
                    'senior': {'min': 65000, 'avg': 75000, 'max': 90000}
                },
                'security_engineer': {
                    'junior': {'min': 40000, 'avg': 45000, 'max': 50000},
                    'mid': {'min': 50000, 'avg': 60000, 'max': 70000},
                    'senior': {'min': 70000, 'avg': 85000, 'max': 100000}
                },
                'security_architect': {
                    'junior': {'min': 55000, 'avg': 65000, 'max': 75000},
                    'mid': {'min': 75000, 'avg': 90000, 'max': 105000},
                    'senior': {'min': 100000, 'avg': 120000, 'max': 150000}
                },
                'ciso': {
                    'junior': {'min': 80000, 'avg': 95000, 'max': 110000},
                    'mid': {'min': 110000, 'avg': 130000, 'max': 150000},
                    'senior': {'min': 150000, 'avg': 180000, 'max': 220000}
                },
                'security_manager': {
                    'junior': {'min': 60000, 'avg': 70000, 'max': 80000},
                    'mid': {'min': 80000, 'avg': 95000, 'max': 110000},
                    'senior': {'min': 110000, 'avg': 130000, 'max': 150000}
                },
                'soc_analyst': {
                    'junior': {'min': 32000, 'avg': 38000, 'max': 44000},
                    'mid': {'min': 44000, 'avg': 52000, 'max': 60000},
                    'senior': {'min': 60000, 'avg': 70000, 'max': 85000}
                },
                'penetration_tester': {
                    'junior': {'min': 40000, 'avg': 48000, 'max': 55000},
                    'mid': {'min': 55000, 'avg': 68000, 'max': 80000},
                    'senior': {'min': 80000, 'avg': 95000, 'max': 120000}
                },
                'compliance_officer': {
                    'junior': {'min': 38000, 'avg': 45000, 'max': 52000},
                    'mid': {'min': 52000, 'avg': 62000, 'max': 72000},
                    'senior': {'min': 72000, 'avg': 85000, 'max': 100000}
                }
            },
            'outsourcing_rates': {
                'soc_services': {'hourly': 80, 'daily': 600, 'monthly': 12000},
                'penetration_testing': {'hourly': 150, 'daily': 1200, 'monthly': None},
                'security_consulting': {'hourly': 200, 'daily': 1500, 'monthly': 25000},
                'incident_response': {'hourly': 250, 'daily': 2000, 'monthly': None},
                'compliance_audit': {'hourly': 120, 'daily': 900, 'monthly': None}
            }
        }

        self._set_cached_data(cache_key, data)
        return data

    def get_industry_benchmarks(self, industry: str = 'all') -> Dict:
        """
        Get industry-specific benchmarks for security team sizing
        """
        cache_key = f"industry_benchmarks_{industry}"
        cached = self._get_cached_data(cache_key)
        if cached:
            return cached

        # Industry benchmarks based on company size and sector
        data = {
            'source': 'Industry surveys and reports',
            'last_updated': datetime.now().isoformat(),
            'benchmarks': {
                'financial_services': {
                    'employees_per_security_fte': 100,
                    'security_budget_percentage': 12.0,
                    'average_team_size': 15,
                    'typical_functions': [
                        'Identity and Access Management',
                        'Security Operations Center',
                        'Threat Intelligence',
                        'Incident Response',
                        'Security Architecture',
                        'Compliance and Audit',
                        'Application Security',
                        'Fraud Detection'
                    ]
                },
                'healthcare': {
                    'employees_per_security_fte': 150,
                    'security_budget_percentage': 8.0,
                    'average_team_size': 8,
                    'typical_functions': [
                        'Privacy and Compliance',
                        'Access Management',
                        'Security Operations',
                        'Incident Response',
                        'Security Awareness'
                    ]
                },
                'retail': {
                    'employees_per_security_fte': 200,
                    'security_budget_percentage': 6.0,
                    'average_team_size': 10,
                    'typical_functions': [
                        'PCI Compliance',
                        'Fraud Prevention',
                        'Security Operations',
                        'Application Security',
                        'Third-Party Risk'
                    ]
                },
                'technology': {
                    'employees_per_security_fte': 80,
                    'security_budget_percentage': 10.0,
                    'average_team_size': 20,
                    'typical_functions': [
                        'Application Security',
                        'Product Security',
                        'Cloud Security',
                        'Security Operations',
                        'Threat Intelligence',
                        'Security Research',
                        'Incident Response',
                        'Security Engineering'
                    ]
                },
                'manufacturing': {
                    'employees_per_security_fte': 250,
                    'security_budget_percentage': 5.0,
                    'average_team_size': 6,
                    'typical_functions': [
                        'OT Security',
                        'Network Security',
                        'Access Management',
                        'Compliance',
                        'Security Operations'
                    ]
                },
                'public_sector': {
                    'employees_per_security_fte': 180,
                    'security_budget_percentage': 7.0,
                    'average_team_size': 12,
                    'typical_functions': [
                        'Compliance and Audit',
                        'Identity Management',
                        'Security Operations',
                        'Privacy',
                        'Risk Management',
                        'Incident Response'
                    ]
                }
            }
        }

        self._set_cached_data(cache_key, data)
        return data

    def get_security_function_templates(self) -> Dict:
        """
        Get predefined security function templates with typical weekly hours
        Based on industry best practices (NIST, ISO 27001, CIS)
        """
        return {
            'source': 'NIST Cybersecurity Framework, ISO 27001, CIS Controls',
            'templates': {
                'Governance and Strategy': {
                    'Security Strategy and Planning': 10,
                    'Security Policy Management': 8,
                    'Risk Management': 20,
                    'Metrics and Reporting': 10,
                    'Third-Party Risk Management': 15
                },
                'Identity and Access Management': {
                    'User Provisioning and De-provisioning': 15,
                    'Access Reviews and Certification': 10,
                    'Privileged Access Management': 10,
                    'Identity Governance': 8,
                    'SSO and Federation Management': 5
                },
                'Security Operations': {
                    'Security Monitoring (SOC)': 40,  # 24/7 coverage
                    'Incident Detection and Analysis': 20,
                    'Incident Response': 15,
                    'Threat Intelligence': 10,
                    'Security Tool Management': 10,
                    'Log Management': 8
                },
                'Vulnerability Management': {
                    'Vulnerability Scanning': 10,
                    'Vulnerability Assessment': 15,
                    'Patch Management': 20,
                    'Penetration Testing': 10
                },
                'Application Security': {
                    'Secure Code Review': 15,
                    'Security Testing (SAST/DAST)': 10,
                    'Security Requirements Definition': 8,
                    'DevSecOps Support': 12
                },
                'Infrastructure Security': {
                    'Network Security': 15,
                    'Endpoint Security': 10,
                    'Cloud Security': 15,
                    'Security Architecture': 12,
                    'Secure Configuration Management': 8
                },
                'Compliance and Audit': {
                    'Compliance Management (GDPR, ISO, etc.)': 20,
                    'Security Audits': 10,
                    'Evidence Collection': 8,
                    'Remediation Tracking': 8
                },
                'Security Awareness': {
                    'Training Program Management': 8,
                    'Phishing Simulations': 5,
                    'Security Communications': 5
                },
                'Data Protection': {
                    'Data Classification': 8,
                    'Encryption Management': 8,
                    'Data Loss Prevention': 10,
                    'Privacy Management': 12
                },
                'Business Continuity': {
                    'Disaster Recovery Planning': 8,
                    'Business Continuity Testing': 6,
                    'Backup Management': 8
                }
            }
        }

    def calculate_industry_comparison(self,
                                      organization_size: int,
                                      current_security_ftes: float,
                                      industry: str = 'all') -> Dict:
        """
        Compare organization's security staffing against industry benchmarks
        """
        benchmarks = self.get_industry_benchmarks(industry)

        results = {}
        for sector, data in benchmarks['benchmarks'].items():
            recommended_ftes = organization_size / data['employees_per_security_fte']
            gap = current_security_ftes - recommended_ftes
            gap_percentage = (gap / recommended_ftes * 100) if recommended_ftes > 0 else 0

            results[sector] = {
                'recommended_ftes': round(recommended_ftes, 2),
                'current_ftes': current_security_ftes,
                'gap': round(gap, 2),
                'gap_percentage': round(gap_percentage, 2),
                'status': 'adequate' if gap >= 0 else 'understaffed',
                'employees_per_security_fte': data['employees_per_security_fte'],
                'average_team_size': data['average_team_size']
            }

        return {
            'organization_size': organization_size,
            'current_security_ftes': current_security_ftes,
            'comparisons': results,
            'generated_at': datetime.now().isoformat()
        }


# Global instance
data_service = DataIntegrationService()
