from flask import Flask, render_template, request, jsonify, send_file
import json
import os
from datetime import datetime
from collections import defaultdict
import io
import csv
from data_integration import data_service
from enhanced_calculator import EnhancedFTECalculator

app = Flask(__name__)

DATA_DIR = 'data'
EXPORT_DIR = 'exports'
for directory in [DATA_DIR, EXPORT_DIR]:
    if not os.path.exists(directory):
        os.makedirs(directory)

class FTECalculator:
    def __init__(self):
        self.data = {
            'organization': '',
            'current_ftes': 0,
            'organization_size': 0,  # Total employees
            'industry': 'technology',  # Default industry
            'annual_salary': 70000,  # Average annual salary
            'functions': [],
            'team_members': [],
            'team_member_skills': {},  # {member_id: {skill: level}}
            'hourly_rate': 0,
            'created_at': None,
            'updated_at': None,
            'outsourcing': {},  # Outsourced services
            'critical_functions': []  # List of critical function names
        }
        self.enhanced = EnhancedFTECalculator()

    def add_function(self, name, weekly_hours, is_future=False):
        """Add a function/service to the catalog"""
        self.data['functions'].append({
            'name': name,
            'weekly_hours': float(weekly_hours),
            'is_future': is_future,
            'id': len(self.data['functions'])
        })

    def add_team_member(self, name, role, performance_multiplier=1.0):
        """Add a team member with performance rating"""
        self.data['team_members'].append({
            'name': name,
            'role': role,
            'performance_multiplier': float(performance_multiplier),
            'id': len(self.data['team_members'])
        })

    def calculate_current_hours(self):
        """Calculate total hours for current functions"""
        return sum(f['weekly_hours'] for f in self.data['functions'] if not f['is_future'])

    def calculate_future_hours(self):
        """Calculate total hours including future functions"""
        return sum(f['weekly_hours'] for f in self.data['functions'])

    def calculate_current_fte_need(self):
        """Calculate current FTE requirement"""
        return self.calculate_current_hours() / 40

    def calculate_future_fte_need(self):
        """Calculate future FTE requirement"""
        return self.calculate_future_hours() / 40

    def calculate_effective_ftes(self):
        """Calculate effective FTE based on team performance"""
        if not self.data['team_members']:
            return self.data['current_ftes']
        return sum(tm['performance_multiplier'] for tm in self.data['team_members'])

    def calculate_deficit(self):
        """Calculate FTE deficit/surplus"""
        current_need = self.calculate_current_fte_need()
        effective_ftes = self.calculate_effective_ftes()
        return current_need - effective_ftes

    def calculate_future_deficit(self):
        """Calculate future FTE deficit/surplus"""
        future_need = self.calculate_future_fte_need()
        effective_ftes = self.calculate_effective_ftes()
        return future_need - effective_ftes

    def calculate_annual_cost(self, fte_count, annual_salary=100000):
        """Calculate annual cost for FTEs"""
        return fte_count * annual_salary

    def get_summary(self):
        """Get complete summary of calculations"""
        current_hours = self.calculate_current_hours()
        future_hours = self.calculate_future_hours()
        current_need = self.calculate_current_fte_need()
        future_need = self.calculate_future_fte_need()
        effective_ftes = self.calculate_effective_ftes()
        current_deficit = self.calculate_deficit()
        future_deficit = self.calculate_future_deficit()

        return {
            'current_hours': round(current_hours, 2),
            'future_hours': round(future_hours, 2),
            'current_fte_need': round(current_need, 2),
            'future_fte_need': round(future_need, 2),
            'effective_ftes': round(effective_ftes, 2),
            'current_deficit': round(current_deficit, 2),
            'future_deficit': round(future_deficit, 2),
            'current_functions_count': len([f for f in self.data['functions'] if not f['is_future']]),
            'future_functions_count': len([f for f in self.data['functions'] if f['is_future']]),
            'total_functions_count': len(self.data['functions']),
            'team_members_count': len(self.data['team_members'])
        }

    def save_to_file(self, filename):
        """Save data to JSON file"""
        self.data['updated_at'] = datetime.now().isoformat()
        if not self.data['created_at']:
            self.data['created_at'] = self.data['updated_at']

        filepath = os.path.join(DATA_DIR, filename)
        with open(filepath, 'w') as f:
            json.dump(self.data, f, indent=2)
        return filepath

    def load_from_file(self, filename):
        """Load data from JSON file"""
        filepath = os.path.join(DATA_DIR, filename)
        with open(filepath, 'r') as f:
            self.data = json.load(f)

    def export_data(self):
        """Export data as JSON string"""
        return json.dumps(self.data, indent=2)

    def import_data(self, json_string):
        """Import data from JSON string"""
        self.data = json.loads(json_string)

    def get_industry_comparison(self):
        """Get industry comparison data"""
        if self.data['organization_size'] > 0:
            return data_service.calculate_industry_comparison(
                self.data['organization_size'],
                self.data['current_ftes'],
                self.data['industry']
            )
        return None

    def get_salary_benchmarks(self):
        """Get salary benchmarks from data service"""
        return data_service.get_salary_benchmarks()

    def get_function_templates(self):
        """Get security function templates"""
        return data_service.get_security_function_templates()

    def calculate_cost_analysis(self):
        """Calculate detailed cost breakdown"""
        outsourced_hours = {}
        outsourcing_rates = {}

        for service, details in self.data.get('outsourcing', {}).items():
            outsourced_hours[service] = details.get('hours_per_week', 0)
            outsourcing_rates[service] = details.get('hourly_rate', 100)

        return self.enhanced.calculate_cost_breakdown(
            self.data['current_ftes'],
            self.data.get('annual_salary', 70000),
            outsourced_hours,
            outsourcing_rates
        )

    def assess_risks(self):
        """Perform risk assessment"""
        required_ftes = self.calculate_future_fte_need()
        return self.enhanced.assess_risk(
            self.data['current_ftes'],
            required_ftes,
            self.data.get('critical_functions', []),
            self.data['functions']
        )

    def export_to_csv(self, filepath):
        """Export data to CSV format"""
        with open(filepath, 'w', newline='', encoding='utf-8') as f:
            writer = csv.writer(f)

            # Organization info
            writer.writerow(['Organization Information'])
            writer.writerow(['Name', self.data['organization']])
            writer.writerow(['Current FTEs', self.data['current_ftes']])
            writer.writerow(['Organization Size', self.data.get('organization_size', 0)])
            writer.writerow(['Industry', self.data.get('industry', 'N/A')])
            writer.writerow(['Annual Salary', self.data.get('annual_salary', 0)])
            writer.writerow([])

            # Functions
            writer.writerow(['Security Functions'])
            writer.writerow(['Name', 'Weekly Hours', 'Type', 'Annual FTE'])
            for func in self.data['functions']:
                func_type = 'Future' if func.get('is_future') else 'Current'
                fte = func['weekly_hours'] / 40
                writer.writerow([func['name'], func['weekly_hours'], func_type, round(fte, 2)])
            writer.writerow([])

            # Team members
            writer.writerow(['Team Members'])
            writer.writerow(['Name', 'Role', 'Performance Multiplier'])
            for member in self.data['team_members']:
                writer.writerow([member['name'], member['role'], member['performance_multiplier']])
            writer.writerow([])

            # Summary
            summary = self.get_summary()
            writer.writerow(['Summary'])
            writer.writerow(['Current Hours', summary['current_hours']])
            writer.writerow(['Future Hours', summary['future_hours']])
            writer.writerow(['Current FTE Need', summary['current_fte_need']])
            writer.writerow(['Future FTE Need', summary['future_fte_need']])
            writer.writerow(['Effective FTEs', summary['effective_ftes']])
            writer.writerow(['Current Deficit', summary['current_deficit']])
            writer.writerow(['Future Deficit', summary['future_deficit']])

# Global calculator instance
calculator = FTECalculator()

@app.route('/')
def index():
    """Main page"""
    return render_template('index.html')

@app.route('/api/data', methods=['GET'])
def get_data():
    """Get current data"""
    return jsonify(calculator.data)

@app.route('/api/summary', methods=['GET'])
def get_summary():
    """Get calculation summary"""
    return jsonify(calculator.get_summary())

@app.route('/api/organization', methods=['POST'])
def set_organization():
    """Set organization details"""
    data = request.json
    calculator.data['organization'] = data.get('organization', '')
    calculator.data['current_ftes'] = float(data.get('current_ftes', 0))
    calculator.data['hourly_rate'] = float(data.get('hourly_rate', 0))
    return jsonify({'success': True})

@app.route('/api/function', methods=['POST'])
def add_function():
    """Add a function"""
    data = request.json
    calculator.add_function(
        data['name'],
        data['weekly_hours'],
        data.get('is_future', False)
    )
    return jsonify({'success': True, 'summary': calculator.get_summary()})

@app.route('/api/function/<int:func_id>', methods=['DELETE'])
def delete_function(func_id):
    """Delete a function"""
    calculator.data['functions'] = [f for f in calculator.data['functions'] if f['id'] != func_id]
    return jsonify({'success': True, 'summary': calculator.get_summary()})

@app.route('/api/team-member', methods=['POST'])
def add_team_member():
    """Add a team member"""
    data = request.json
    calculator.add_team_member(
        data['name'],
        data['role'],
        data.get('performance_multiplier', 1.0)
    )
    return jsonify({'success': True, 'summary': calculator.get_summary()})

@app.route('/api/team-member/<int:member_id>', methods=['DELETE'])
def delete_team_member(member_id):
    """Delete a team member"""
    calculator.data['team_members'] = [tm for tm in calculator.data['team_members'] if tm['id'] != member_id]
    return jsonify({'success': True, 'summary': calculator.get_summary()})

@app.route('/api/save', methods=['POST'])
def save_data():
    """Save data to file"""
    data = request.json
    filename = data.get('filename', f'fte_data_{datetime.now().strftime("%Y%m%d_%H%M%S")}.json')
    if not filename.endswith('.json'):
        filename += '.json'
    filepath = calculator.save_to_file(filename)
    return jsonify({'success': True, 'filename': filename})

@app.route('/api/load', methods=['POST'])
def load_data():
    """Load data from file"""
    data = request.json
    filename = data.get('filename')
    try:
        calculator.load_from_file(filename)
        return jsonify({'success': True, 'data': calculator.data})
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 400

@app.route('/api/files', methods=['GET'])
def list_files():
    """List saved files"""
    files = [f for f in os.listdir(DATA_DIR) if f.endswith('.json')]
    return jsonify({'files': files})

@app.route('/api/export', methods=['GET'])
def export_data():
    """Export current data"""
    json_data = calculator.export_data()
    return jsonify({'data': json_data})

@app.route('/api/import', methods=['POST'])
def import_data():
    """Import data"""
    data = request.json
    try:
        calculator.import_data(data['json_data'])
        return jsonify({'success': True})
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 400

@app.route('/api/reset', methods=['POST'])
def reset_data():
    """Reset all data"""
    global calculator
    calculator = FTECalculator()
    return jsonify({'success': True})

# Enhanced API endpoints

@app.route('/api/benchmarks/salary', methods=['GET'])
def get_salary_benchmarks():
    """Get salary benchmarks"""
    benchmarks = calculator.get_salary_benchmarks()
    return jsonify(benchmarks)

@app.route('/api/benchmarks/industry', methods=['GET'])
def get_industry_benchmarks():
    """Get industry benchmarks"""
    industry = request.args.get('industry', 'all')
    benchmarks = data_service.get_industry_benchmarks(industry)
    return jsonify(benchmarks)

@app.route('/api/benchmarks/comparison', methods=['GET'])
def get_industry_comparison():
    """Get industry comparison for current organization"""
    comparison = calculator.get_industry_comparison()
    if comparison:
        return jsonify(comparison)
    return jsonify({'error': 'Organization size not set'}), 400

@app.route('/api/templates/functions', methods=['GET'])
def get_function_templates():
    """Get security function templates"""
    templates = calculator.get_function_templates()
    return jsonify(templates)

@app.route('/api/templates/apply', methods=['POST'])
def apply_function_template():
    """Apply a function template to add multiple functions"""
    data = request.json
    category = data.get('category')
    templates = calculator.get_function_templates()

    if category in templates.get('templates', {}):
        for func_name, hours in templates['templates'][category].items():
            calculator.add_function(func_name, hours, data.get('is_future', False))
        return jsonify({'success': True, 'summary': calculator.get_summary()})

    return jsonify({'error': 'Template category not found'}), 404

@app.route('/api/cost-analysis', methods=['GET'])
def get_cost_analysis():
    """Get detailed cost analysis"""
    analysis = calculator.calculate_cost_analysis()
    return jsonify(analysis)

@app.route('/api/risk-assessment', methods=['GET'])
def get_risk_assessment():
    """Get risk assessment"""
    assessment = calculator.assess_risks()
    return jsonify(assessment)

@app.route('/api/outsourcing', methods=['POST'])
def add_outsourcing():
    """Add outsourced service"""
    data = request.json
    service_name = data.get('service_name')
    calculator.data['outsourcing'][service_name] = {
        'hours_per_week': float(data.get('hours_per_week', 0)),
        'hourly_rate': float(data.get('hourly_rate', 100)),
        'description': data.get('description', '')
    }
    return jsonify({'success': True})

@app.route('/api/outsourcing/<service_name>', methods=['DELETE'])
def delete_outsourcing(service_name):
    """Delete outsourced service"""
    if service_name in calculator.data['outsourcing']:
        del calculator.data['outsourcing'][service_name]
        return jsonify({'success': True})
    return jsonify({'error': 'Service not found'}), 404

@app.route('/api/critical-functions', methods=['POST'])
def set_critical_functions():
    """Set critical functions"""
    data = request.json
    calculator.data['critical_functions'] = data.get('functions', [])
    return jsonify({'success': True})

@app.route('/api/skills/member', methods=['POST'])
def add_member_skills():
    """Add skills to a team member"""
    data = request.json
    member_id = data.get('member_id')
    skills = data.get('skills', {})
    calculator.data['team_member_skills'][str(member_id)] = skills
    return jsonify({'success': True})

@app.route('/api/skills/gap-analysis', methods=['POST'])
def get_skill_gap_analysis():
    """Get skill gap analysis"""
    data = request.json
    required_skills = data.get('required_skills', {})

    # Convert team member skills to list format
    team_skills = [
        {'member_id': k, 'skills': v}
        for k, v in calculator.data.get('team_member_skills', {}).items()
    ]

    gap_analysis = calculator.enhanced.calculate_skill_gap(required_skills, team_skills)
    return jsonify(gap_analysis)

@app.route('/api/scenario', methods=['POST'])
def create_scenario():
    """Create a new scenario"""
    data = request.json
    scenario = calculator.enhanced.create_scenario(
        data.get('name'),
        data.get('description'),
        float(data.get('ftes', 0)),
        data.get('functions', []),
        data.get('outsourcing', {})
    )
    return jsonify({'success': True, 'scenario': scenario})

@app.route('/api/scenarios', methods=['GET'])
def list_scenarios():
    """List all scenarios"""
    return jsonify({'scenarios': calculator.enhanced.scenarios})

@app.route('/api/scenarios/compare', methods=['POST'])
def compare_scenarios():
    """Compare multiple scenarios"""
    data = request.json
    scenario_ids = data.get('scenario_ids', [])
    annual_salary = calculator.data.get('annual_salary', 70000)

    comparison = calculator.enhanced.compare_scenarios(scenario_ids, annual_salary)
    return jsonify(comparison)

@app.route('/api/roi-analysis', methods=['POST'])
def calculate_roi():
    """Calculate ROI analysis"""
    data = request.json
    roi = calculator.enhanced.calculate_roi_analysis(
        float(data.get('investment_amount', 0)),
        int(data.get('prevented_incidents_per_year', 0)),
        float(data.get('average_incident_cost', 0)),
        float(data.get('implementation_cost', 0))
    )
    return jsonify(roi)

@app.route('/api/export/csv', methods=['GET'])
def export_csv():
    """Export data to CSV"""
    filename = f'fte_export_{datetime.now().strftime("%Y%m%d_%H%M%S")}.csv'
    filepath = os.path.join(EXPORT_DIR, filename)
    calculator.export_to_csv(filepath)
    return send_file(filepath, as_attachment=True, download_name=filename)

@app.route('/api/export/detailed-json', methods=['GET'])
def export_detailed_json():
    """Export detailed data including enhanced features"""
    detailed_data = {
        'basic_data': calculator.data,
        'enhanced_data': calculator.enhanced.export_enhanced_data(),
        'summary': calculator.get_summary(),
        'exported_at': datetime.now().isoformat()
    }
    return jsonify(detailed_data)

@app.route('/api/employment-stats', methods=['GET'])
def get_employment_stats():
    """Get employment statistics from external sources"""
    stats = data_service.get_employment_statistics()
    return jsonify(stats)

if __name__ == '__main__':
    app.run(debug=True, port=5000)
