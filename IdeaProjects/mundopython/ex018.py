import math
import random
n = (random.randrange(1,180))
tan = math.tan(math.radians(n))
cos = math.cos(math.radians(n))
sen = math.sin(math.radians(n))
print('o valor do seno de {} é {:.2f}'.format(n,sen))
print('o valor de cosseno de {} é {:.2f}'.format(n, cos))
print ('o valor da tangente de {} é {:.2f}'.format(n, tan))