import os
def get_input_from_test(file_name):
  filepath=os.path.join(os.getcwd(),file_name)
  f=open(filepath,"r+")

  content=f.read().strip()
  number=float(content)
  return number
file_name="variable123.txt"
data=get_input_from_test(file_name)
try:
  file_name="variable.txt"
  data=get_input_from_test(file_name)
except FileNotFoundError:
  pass


