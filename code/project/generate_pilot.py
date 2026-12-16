import random, sys
from pathlib import Path
import numpy as np
root=Path('/root/autodl-tmp/prml-final')
sys.path.insert(0,str(root/'course/FinalProject/topic2-vlm-games/generators/sokoban'))
import main
random.seed(2026)
np.random.seed(2026)
main.generate_dataset(100,str(root/'data/pilot/sokoban'))
