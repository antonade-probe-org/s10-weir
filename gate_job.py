"""Import of saved gate jobs."""
import pickle


def load_job(blob):
    return pickle.loads(blob)
