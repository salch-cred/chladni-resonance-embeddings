import numpy as np
class ChladniEmbedding:
    def get_pattern(self, x, y, n, m):
        return float(np.sin(n * np.pi * x) * np.sin(m * np.pi * y) - np.sin(m * np.pi * x) * np.sin(n * np.pi * y))