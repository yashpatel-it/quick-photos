import requests

files = {'image_0': open('test.png', 'rb')}
data = {'copies_0': '6', 'width': '390', 'height': '480', 'border': '2', 'spacing': '10'}
response = requests.post('http://127.0.0.1:5000/process', files=files, data=data)
print('Status:', response.status_code)
print('Response:', response.text)