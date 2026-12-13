from pathlib import Path
from urllib.request import urlretrieve

url = 'https://raw.githubusercontent.com/ugapanyuk/BKIT_2021/main/notebooks/fp/files/data_light.json'
if __name__ == '__main__':
    urlretrieve(url, Path(__file__).with_name('data_light.json'))
