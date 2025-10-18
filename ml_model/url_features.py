import re
import numpy as np

def extract_features(url):
    features = []
    features.append(len(url))
    features.append(url.count('.'))
    features.append(1 if 'https' in url else 0)
    features.append(len(re.findall(r'[0-9]', url)))
    features.append(len(re.findall(r'[A-Z]', url)))
    features.append(1 if re.search(r'\.exe|\.zip|\.scr|\.tar', url) else 0)
    return np.array(features).reshape(1, -1)
