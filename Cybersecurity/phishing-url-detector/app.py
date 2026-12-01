from __future__ import annotations
import os
from pathlib import Path
from flask import Flask, jsonify, render_template, request
from feature_extraction import extract_features
from model import load_model


def create_app(classifier=None):
    app = Flask(__name__)
    model_path = Path(os.environ.get('PHISHING_MODEL_PATH', Path(__file__).with_name('model.joblib')))
    app.config['CLASSIFIER'] = classifier

    def get_classifier():
        if app.config['CLASSIFIER'] is None:
            app.config['CLASSIFIER'] = load_model(model_path)
        return app.config['CLASSIFIER']

    @app.get('/health')
    def health():
        try:
            get_classifier()
            return jsonify(status='ready', model='loaded')
        except FileNotFoundError:
            return jsonify(status='not_ready', model='missing'), 503

    @app.route('/', methods=['GET', 'POST'])
    def index():
        result = None
        error = None
        if request.method == 'POST':
            try:
                url = request.form.get('url', '')
                label = int(get_classifier().predict([extract_features(url)])[0])
                result = 'Demo classifier flags this URL as phishing-like' if label == 1 else 'Demo classifier classifies this URL as legitimate-like'
            except FileNotFoundError as exc:
                error = str(exc)
            except (ValueError, TypeError) as exc:
                error = str(exc)
        return render_template('index.html', result=result, error=error)

    @app.post('/api/check')
    def check():
        body = request.get_json(silent=True) or {}
        try:
            url = body.get('url', '')
            label = int(get_classifier().predict([extract_features(url)])[0])
            return jsonify(label=label, classification='phishing-like' if label == 1 else 'legitimate-like', disclaimer='Small demonstration model; not a security verdict.' )
        except FileNotFoundError as exc:
            return jsonify(error=str(exc)), 503
        except (ValueError, TypeError) as exc:
            return jsonify(error=str(exc)), 400

    return app

app = create_app()

if __name__ == '__main__':
    create_app().run(host='127.0.0.1', port=5000, debug=False)
