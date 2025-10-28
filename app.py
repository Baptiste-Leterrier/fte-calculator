from flask import Flask, render_template, request, jsonify, send_file
import json
import os
from datetime import datetime
from collections import defaultdict
import io

app = Flask(__name__)

DATA_DIR = 'data'
if not os.path.exists(DATA_DIR):
    os.makedirs(DATA_DIR)

class FTECalculator:
    def __init__(self):
        self.data = {
            'organization': '',
            'current_ftes': 0,
            'functions': [],
            'team_members': [],
            'hourly_rate': 0,
            'created_at': None,
            'updated_at': None
        }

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

if __name__ == '__main__':
    app.run(debug=True, port=5000)
