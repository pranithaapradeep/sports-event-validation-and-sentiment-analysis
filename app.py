"""Web interface for sports event validation."""
from flask import Flask, render_template, request, flash, redirect, url_for
import os
from data_loader import load_events
from validator import validate_event
from reporter import generate_report
from transformers import pipeline

app = Flask(__name__)
app.secret_key = 'sports-validation-key'
app.config['UPLOAD_FOLDER'] = 'uploads'
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024  # 16MB max

os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)

# Load sentiment analysis model
sentiment_analyzer = pipeline('sentiment-analysis', model='distilbert-base-uncased-finetuned-sst-2-english', revision='af0f99b')


@app.route('/')
def index():
    return render_template('index.html')


@app.route('/validate', methods=['POST'])
def validate():
    if 'file' not in request.files:
        flash('No file uploaded')
        return redirect(url_for('index'))
    
    file = request.files['file']
    if file.filename == '':
        flash('No file selected')
        return redirect(url_for('index'))
    
    if not file.filename.endswith('.csv'):
        flash('Please upload a CSV file')
        return redirect(url_for('index'))
    
    filepath = os.path.join(app.config['UPLOAD_FOLDER'], file.filename)
    file.save(filepath)
    
    try:
        events = load_events(filepath)
        validation_results = {}
        seen_events = set()
        
        for event in events:
            event_id = event.get('event_id', 'unknown')
            errors = validate_event(event, seen_events)
            validation_results[event_id] = errors
        
        total_errors = sum(len(errors) for errors in validation_results.values())
        
        return render_template('results.html', 
                             total_events=len(events),
                             total_errors=total_errors,
                             results=validation_results)
    except Exception as e:
        flash(f'Error processing file: {str(e)}')
        return redirect(url_for('index'))
    finally:
        if os.path.exists(filepath):
            os.remove(filepath)


@app.route('/sentiment')
def sentiment():
    return render_template('sentiment.html')


@app.route('/analyze_sentiment', methods=['POST'])
def analyze_sentiment():
    commentary = request.form.get('commentary', '').strip()
    
    if not commentary:
        flash('Please enter commentary text')
        return redirect(url_for('sentiment'))
    
    try:
        # Split into sentences for better analysis
        sentences = [s.strip() for s in commentary.split('.') if s.strip()]
        results = []
        
        for sentence in sentences:
            if len(sentence) > 5:  # Skip very short fragments
                result = sentiment_analyzer(sentence[:512])[0]  # Limit to 512 chars
                results.append({
                    'text': sentence,
                    'sentiment': result['label'],
                    'score': round(result['score'] * 100, 2)
                })
        
        # Overall sentiment
        if results:
            avg_positive = sum(1 for r in results if r['sentiment'] == 'POSITIVE') / len(results)
            overall = 'POSITIVE' if avg_positive > 0.5 else 'NEGATIVE'
        else:
            overall = 'NEUTRAL'
        
        return render_template('sentiment_results.html', 
                             results=results, 
                             overall=overall,
                             commentary=commentary)
    except Exception as e:
        flash(f'Error analyzing sentiment: {str(e)}')
        return redirect(url_for('sentiment'))


if __name__ == '__main__':
    app.run(debug=True)
