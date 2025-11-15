"""
Enhanced FTE Calculator with Skills Matrix, Risk Assessment, and Advanced Analytics
"""

from datetime import datetime
from typing import Dict, List, Optional
import json


class EnhancedFTECalculator:
    """Extended FTE Calculator with advanced features"""

    def __init__(self):
        self.skills_matrix = []
        self.scenarios = []
        self.risk_assessments = []

    def add_skill_requirement(self, function_name: str, required_skills: List[str],
                             proficiency_level: str = 'intermediate') -> Dict:
        """
        Add skill requirements for a security function

        Args:
            function_name: Name of the security function
            required_skills: List of required skills
            proficiency_level: beginner, intermediate, advanced, expert
        """
        skill_req = {
            'id': len(self.skills_matrix),
            'function_name': function_name,
            'required_skills': required_skills,
            'proficiency_level': proficiency_level,
            'created_at': datetime.now().isoformat()
        }
        self.skills_matrix.append(skill_req)
        return skill_req

    def add_team_member_skills(self, member_id: int, skills: Dict[str, str]) -> Dict:
        """
        Add skills to a team member

        Args:
            member_id: Team member ID
            skills: Dict of {skill_name: proficiency_level}
        """
        return {
            'member_id': member_id,
            'skills': skills,
            'updated_at': datetime.now().isoformat()
        }

    def calculate_skill_gap(self, required_skills: Dict, team_skills: List[Dict]) -> Dict:
        """
        Calculate skill gaps between requirements and team capabilities
        """
        gaps = {}
        covered = {}

        for skill, required_level in required_skills.items():
            skill_levels = {'beginner': 1, 'intermediate': 2, 'advanced': 3, 'expert': 4}
            required_numeric = skill_levels.get(required_level, 2)

            max_team_level = 0
            coverage_count = 0

            for team_member in team_skills:
                member_skills = team_member.get('skills', {})
                if skill in member_skills:
                    member_level = skill_levels.get(member_skills[skill], 0)
                    max_team_level = max(max_team_level, member_level)
                    if member_level >= required_numeric:
                        coverage_count += 1

            if max_team_level < required_numeric:
                gaps[skill] = {
                    'required': required_level,
                    'current_best': list(skill_levels.keys())[max_team_level] if max_team_level > 0 else 'none',
                    'gap': required_numeric - max_team_level,
                    'coverage_count': coverage_count
                }
            else:
                covered[skill] = {
                    'required': required_level,
                    'coverage_count': coverage_count
                }

        return {
            'gaps': gaps,
            'covered': covered,
            'total_skills_required': len(required_skills),
            'skills_with_gaps': len(gaps),
            'coverage_percentage': round((len(covered) / len(required_skills) * 100) if required_skills else 100, 2)
        }

    def calculate_cost_breakdown(self,
                                 internal_ftes: float,
                                 internal_annual_salary: float,
                                 outsourced_hours_per_week: Dict[str, float],
                                 outsourcing_rates: Dict[str, float]) -> Dict:
        """
        Calculate detailed cost breakdown for internal vs outsourced resources

        Args:
            internal_ftes: Number of internal FTEs
            internal_annual_salary: Average annual salary per FTE
            outsourced_hours_per_week: Dict of {service_name: hours_per_week}
            outsourcing_rates: Dict of {service_name: hourly_rate}
        """
        # Internal costs
        base_salary_cost = internal_ftes * internal_annual_salary

        # Additional internal costs (benefits, overhead, tools)
        benefits_multiplier = 1.30  # 30% for benefits
        overhead_multiplier = 1.15  # 15% for overhead (office, equipment)
        tools_per_fte = 5000  # Annual cost for security tools per FTE
        training_per_fte = 3000  # Annual training budget per FTE

        total_internal_cost = (
            base_salary_cost * benefits_multiplier * overhead_multiplier +
            (tools_per_fte + training_per_fte) * internal_ftes
        )

        # Outsourcing costs
        outsourcing_breakdown = {}
        total_outsourcing_cost = 0

        for service, hours_per_week in outsourced_hours_per_week.items():
            hourly_rate = outsourcing_rates.get(service, 100)
            annual_cost = hours_per_week * 52 * hourly_rate
            total_outsourcing_cost += annual_cost

            outsourcing_breakdown[service] = {
                'hours_per_week': hours_per_week,
                'hourly_rate': hourly_rate,
                'weekly_cost': hours_per_week * hourly_rate,
                'annual_cost': annual_cost
            }

        # Total costs
        total_cost = total_internal_cost + total_outsourcing_cost

        return {
            'internal': {
                'ftes': internal_ftes,
                'base_salary': base_salary_cost,
                'with_benefits': base_salary_cost * benefits_multiplier,
                'with_overhead': base_salary_cost * benefits_multiplier * overhead_multiplier,
                'tools_cost': tools_per_fte * internal_ftes,
                'training_cost': training_per_fte * internal_ftes,
                'total': total_internal_cost,
                'cost_per_fte': total_internal_cost / internal_ftes if internal_ftes > 0 else 0
            },
            'outsourcing': {
                'breakdown': outsourcing_breakdown,
                'total': total_outsourcing_cost
            },
            'combined': {
                'total_annual_cost': total_cost,
                'internal_percentage': (total_internal_cost / total_cost * 100) if total_cost > 0 else 0,
                'outsourcing_percentage': (total_outsourcing_cost / total_cost * 100) if total_cost > 0 else 0
            }
        }

    def create_scenario(self, name: str, description: str,
                       ftes: float, functions: List[Dict],
                       outsourcing: Dict = None) -> Dict:
        """
        Create a staffing scenario for comparison
        """
        scenario = {
            'id': len(self.scenarios),
            'name': name,
            'description': description,
            'ftes': ftes,
            'functions': functions,
            'outsourcing': outsourcing or {},
            'created_at': datetime.now().isoformat()
        }
        self.scenarios.append(scenario)
        return scenario

    def compare_scenarios(self, scenario_ids: List[int],
                         annual_salary: float = 70000) -> Dict:
        """
        Compare multiple scenarios side by side
        """
        comparisons = []

        for scenario_id in scenario_ids:
            if scenario_id < len(self.scenarios):
                scenario = self.scenarios[scenario_id]

                # Calculate metrics for this scenario
                total_hours = sum(f.get('weekly_hours', 0) for f in scenario['functions'])
                fte_need = total_hours / 40
                deficit = fte_need - scenario['ftes']

                comparisons.append({
                    'scenario': scenario,
                    'metrics': {
                        'total_weekly_hours': total_hours,
                        'fte_need': round(fte_need, 2),
                        'fte_provided': scenario['ftes'],
                        'deficit': round(deficit, 2),
                        'estimated_annual_cost': scenario['ftes'] * annual_salary,
                        'functions_count': len(scenario['functions'])
                    }
                })

        return {
            'scenarios': comparisons,
            'comparison_date': datetime.now().isoformat()
        }

    def assess_risk(self,
                   current_ftes: float,
                   required_ftes: float,
                   critical_functions: List[str],
                   current_functions: List[Dict]) -> Dict:
        """
        Assess security risks based on staffing levels
        """
        deficit = required_ftes - current_ftes
        deficit_percentage = (deficit / required_ftes * 100) if required_ftes > 0 else 0

        # Calculate coverage of critical functions
        current_function_names = [f['name'] for f in current_functions if not f.get('is_future', False)]
        critical_coverage = [f for f in critical_functions if f in current_function_names]
        critical_gaps = [f for f in critical_functions if f not in current_function_names]

        # Risk level determination
        if deficit_percentage <= 0:
            risk_level = 'Low'
            risk_score = 1
        elif deficit_percentage <= 15:
            risk_level = 'Medium'
            risk_score = 2
        elif deficit_percentage <= 30:
            risk_level = 'High'
            risk_score = 3
        else:
            risk_level = 'Critical'
            risk_score = 4

        # Adjust risk based on critical function coverage
        critical_coverage_pct = (len(critical_coverage) / len(critical_functions) * 100) if critical_functions else 100
        if critical_coverage_pct < 80 and risk_score < 4:
            risk_score += 1
            risk_level = ['Low', 'Medium', 'High', 'Critical'][risk_score - 1]

        risks = []

        if deficit > 0:
            risks.append({
                'category': 'Staffing',
                'description': f'Team is understaffed by {round(deficit, 2)} FTEs ({round(deficit_percentage, 1)}%)',
                'impact': 'High',
                'likelihood': 'High'
            })

        if critical_gaps:
            risks.append({
                'category': 'Critical Functions',
                'description': f'Missing coverage for critical functions: {", ".join(critical_gaps)}',
                'impact': 'Critical',
                'likelihood': 'High'
            })

        if current_ftes > 0 and deficit > current_ftes * 0.5:
            risks.append({
                'category': 'Team Burnout',
                'description': 'High risk of team burnout due to excessive workload',
                'impact': 'High',
                'likelihood': 'Medium'
            })

        if deficit_percentage > 20:
            risks.append({
                'category': 'Incident Response',
                'description': 'Inadequate capacity for effective incident response',
                'impact': 'Critical',
                'likelihood': 'Medium'
            })

        assessment = {
            'risk_level': risk_level,
            'risk_score': risk_score,
            'deficit_ftes': round(deficit, 2),
            'deficit_percentage': round(deficit_percentage, 2),
            'critical_functions': {
                'total': len(critical_functions),
                'covered': len(critical_coverage),
                'gaps': critical_gaps,
                'coverage_percentage': round(critical_coverage_pct, 2)
            },
            'identified_risks': risks,
            'recommendations': self._generate_risk_recommendations(deficit, critical_gaps, risk_level),
            'assessed_at': datetime.now().isoformat()
        }

        self.risk_assessments.append(assessment)
        return assessment

    def _generate_risk_recommendations(self, deficit: float,
                                      critical_gaps: List[str],
                                      risk_level: str) -> List[str]:
        """Generate recommendations based on risk assessment"""
        recommendations = []

        if deficit > 0:
            if deficit >= 3:
                recommendations.append(
                    f'Immediate action required: Hire {int(deficit)} additional security personnel'
                )
            else:
                recommendations.append(
                    f'Consider hiring {int(deficit) + 1} additional security personnel within 6 months'
                )

        if critical_gaps:
            recommendations.append(
                f'Prioritize coverage for critical functions: {", ".join(critical_gaps[:3])}'
            )
            recommendations.append(
                'Consider outsourcing critical functions until internal capacity is built'
            )

        if risk_level in ['High', 'Critical']:
            recommendations.append(
                'Implement automation and security tooling to increase team efficiency'
            )
            recommendations.append(
                'Review and prioritize security functions - consider deprioritizing lower-risk activities'
            )

        recommendations.append(
            'Develop cross-training program to improve team resilience'
        )

        return recommendations

    def calculate_roi_analysis(self,
                              investment_amount: float,
                              prevented_incidents_per_year: int,
                              average_incident_cost: float,
                              implementation_cost: float = 0) -> Dict:
        """
        Calculate ROI for security staffing investment
        """
        annual_prevented_costs = prevented_incidents_per_year * average_incident_cost
        total_investment = investment_amount + implementation_cost

        annual_roi = ((annual_prevented_costs - investment_amount) / total_investment * 100) if total_investment > 0 else 0
        payback_period = (total_investment / annual_prevented_costs) if annual_prevented_costs > 0 else float('inf')

        return {
            'investment': {
                'annual_staffing_cost': investment_amount,
                'implementation_cost': implementation_cost,
                'total_investment': total_investment
            },
            'benefits': {
                'prevented_incidents_per_year': prevented_incidents_per_year,
                'average_incident_cost': average_incident_cost,
                'annual_prevented_costs': annual_prevented_costs
            },
            'roi': {
                'annual_roi_percentage': round(annual_roi, 2),
                'payback_period_years': round(payback_period, 2) if payback_period != float('inf') else 'N/A',
                'net_annual_benefit': annual_prevented_costs - investment_amount,
                'three_year_benefit': (annual_prevented_costs - investment_amount) * 3
            }
        }

    def export_enhanced_data(self) -> Dict:
        """Export all enhanced calculator data"""
        return {
            'skills_matrix': self.skills_matrix,
            'scenarios': self.scenarios,
            'risk_assessments': self.risk_assessments,
            'exported_at': datetime.now().isoformat()
        }

    def import_enhanced_data(self, data: Dict):
        """Import enhanced calculator data"""
        self.skills_matrix = data.get('skills_matrix', [])
        self.scenarios = data.get('scenarios', [])
        self.risk_assessments = data.get('risk_assessments', [])
