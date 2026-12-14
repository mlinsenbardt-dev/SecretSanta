#!/usr/bin/python

import xml.etree.ElementTree as participantList
import sys
import re
from User import User

def GenXML(list):
	#Create the root and write out elements from list
	thisYear = '2026'
	root = participantList.Element("Users")
	for element in list:
		user = participantList.SubElement(root, "User")
		participantList.SubElement(user, "FirstName").text = element.first_name
		participantList.SubElement(user, "LastName").text = element.last_name
		#double check if the input is in correct email format
		if re.match(r"^\S+@\S+\.\S+$",element.email):
			participantList.SubElement(user, "Email").text = element.email
		else:
			print("Invalid email entered!")
			return False
	#Write the output to 'participantList.xml'
	tree = participantList.ElementTree(root)
	tree.write('participantList' + thisYear + '.xml')
	return True

def main(argv):
	#Globals
	list = []
	count = input("Enter the number of participants:")
	for x in range(int(count)):
		print("Participant # ", x+1)
		fname = input("Enter the first name:")
		lname = input("Enter the last name:")
		validEmail = False
		while not validEmail:
			email = input("Enter the email:")
			if re.match(r"^\S+@\S+\.\S+$",email):
				validEmail = True
				user = User(fname,lname,email)
				user.display()
				list.append(user)
			else:
				print("Invalid email! Please enter the participant's email address again.")
	#Write xml file
	xml = GenXML(list)
if __name__ == "__main__":
	main(sys.argv[1:])
