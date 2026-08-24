"""
Advanced Car Racing Game - Flask Backend
Serves the game frontend and manages best times
"""

from flask import Flask, render_template, jsonify, request
import json
import os

app = Flask(__name__)
SAVE_FILE = 'best_times.json'


def load_best_times():
    """Load best race times from file"""
    if os.path.exists(SAVE_FILE):
        try:
            with open(SAVE_FILE, 'r') as f:
                return json.load(f)
        except:
            return {'times': []}
    return {'times': []}


def save_best_times(data):
    """Save best race times to file"""
    with open(SAVE_FILE, 'w') as f:
        json.dump(data, f, indent=2)


@app.route('/')
def index():
    """Serve the main game page"""
    return render_template('index.html')


@app.route('/api/best-times', methods=['GET'])
def get_best_times():
    """Retrieve best race times"""
    return jsonify(load_best_times())


@app.route('/api/best-times', methods=['POST'])
def save_best_time():
    """Save a new best time"""
    data = request.json
    
    # Validate data
    if not data or 'time' not in data or 'lap_count' not in data:
        return jsonify({'error': 'Invalid data'}), 400
    
    times = load_best_times()
    times['times'].append({
        'time': data['time'],
        'lap_count': data['lap_count'],
        'timestamp': data.get('timestamp', '')
    })
    
    # Sort and keep only top 10
    times['times'].sort(key=lambda x: x['time'])
    times['times'] = times['times'][:10]
    
    save_best_times(times)
    return jsonify({'status': 'saved', 'rank': len(times['times'])})


@app.route('/api/health', methods=['GET'])
def health():
    """Health check endpoint"""
    return jsonify({'status': 'ok'})


if __name__ == '__main__':
    app.run(debug=True, port=5000)
