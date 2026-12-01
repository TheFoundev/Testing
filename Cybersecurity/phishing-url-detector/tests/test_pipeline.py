import tempfile
import unittest
from pathlib import Path
from feature_extraction import extract_features

class FeatureTests(unittest.TestCase):
    def test_feature_vector_is_deterministic_and_local(self):
        values = extract_features('https://login.example.test/a?q=1')
        self.assertEqual(len(values), 12)
        self.assertEqual(values, extract_features('https://login.example.test/a?q=1'))
        self.assertEqual(values[1], 1.0)
        self.assertEqual(values[10], 1.0)

    def test_rejects_invalid_inputs(self):
        for value in ('', 'ftp://example.test', 'http://example.test:bad', 'x' * 2049):
            with self.subTest(value=value[:24]), self.assertRaises(ValueError):
                extract_features(value)

try:
    import sklearn  # noqa: F401
    import joblib  # noqa: F401
    from model import train_model, load_model
except ImportError:
    train_model = load_model = None

@unittest.skipIf(train_model is None, 'scikit-learn/joblib are not installed')
class TrainingTests(unittest.TestCase):
    def test_training_writes_reusable_model_and_metrics(self):
        root = Path(__file__).resolve().parents[1]
        with tempfile.TemporaryDirectory() as temp:
            output = Path(temp) / 'demo.joblib'
            metrics = train_model(root / 'dataset.csv', output)
            self.assertTrue(output.is_file())
            self.assertEqual(metrics['rows'], 6)
            self.assertIn('accuracy', metrics)
            self.assertEqual(len(load_model(output).predict([extract_features('https://example.test')])), 1)

try:
    from app import create_app
except ImportError:
    create_app = None

@unittest.skipIf(create_app is None, 'Flask is not installed')
class RouteTests(unittest.TestCase):
    def test_health_and_json_validation(self):
        class Fake:
            def predict(self, rows): return [0]
        client = create_app(Fake()).test_client()
        self.assertEqual(client.get('/health').status_code, 200)
        self.assertEqual(client.post('/api/check', json={'url': 'bad://x'}).status_code, 400)
        self.assertEqual(client.post('/api/check', json={'url': 'https://example.test'}).status_code, 200)

if __name__ == '__main__': unittest.main()
