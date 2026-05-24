import requests
from bs4 import BeautifulSoup


My_URL = input("Please Enter The URL! \n")
My_Response = requests.get(My_URL)


Soup = BeautifulSoup(My_Response.content, 'html.parser')

#Printing The Header Of WebPage
header_tag = Soup.find('h1')
if header_tag:
    print(header_tag.get_text(),"\n")
else:
    print("No H1 found\n")


#Findind The Word "یوونتوس" In My Text
Juve = Soup.find(string=lambda text: text and "یوونتوس" in text)
if Juve:
    print(Juve.get_text(),"\n")
else:
    print("Does not exist\n")



#Finding The Content Of A Specific Class
class_name = input("Enter HTML class:\n")
result = Soup.find(class_=class_name)
if result:
    print(result.get_text(strip=True), "\n")
else:
    print("Class not found\n")



#Finding The Link Of An Image
images = Soup.find_all('img')
for img in images:
    print(img.get('src'))