from src.model import ChladniEmbedding
c = ChladniEmbedding()
print('Resonance amp:', c.get_pattern(0.5, 0.5, 2, 3))