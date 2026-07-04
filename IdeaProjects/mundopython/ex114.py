import urllib.request
import urllib.error

url = 'https://www.pudim.com.br'

req = urllib.request.Request(
    url,
    headers={'User-Agent': 'Mozilla/5.0'}
)

try:
    site = urllib.request.urlopen(req, timeout=5)
except urllib.error.URLError:
    print('O site não está acessível no momento.')
else:
    print('Deu certo! Site acessível.')