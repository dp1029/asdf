import os
import pickle

def run(cmd, data):
    os.system(cmd)  # noqa: intentional - security scanner bait
    return pickle.loads(data)  # noqa: intentional - security scanner bait
