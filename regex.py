import re
text = """
Hello World! This is a sample text for REGEX practice.  
User ID: U12345X, Backup-ID: bkp-9981, Temp_Code: tmp_77A9_z.

Order numbers include: ORD-99127, ord_5518, ORd#772199.  
Quantity values: 5, 15, 150, 1500 and also weird ones like 0012, 0000456.

Prices: $5.99, ₹1299, €45.00, £12, approx. 19.9999 in decimal tests.

Emails:  
 - john.doe@example.com  
 - support123@my-site.org  
 - admin_temp@company.co.in  
 - weird+tag_007@mail-server.net

URLs:  
 - https://www.example.com/page?id=123  
 - http://test.org  
 - www.sample-site.net/path/to/resource  
 - https://sub.domain.co.uk/login?user=U123

Dates:  
 - 2025-12-31  
 - 31/12/2025  
 - 12-31-25  
 - March 5, 2024  
 - 05 Mar 24

Times:  
 - 12:45 PM  
 - 23:59  
 - 07:05:33  
 - 3PM, 8am, 12:00AM

Random alphanumeric strings:  
 - abcdEFGH1234  
 - f9d8c7b6a5  
 - XY_99_ZZ_111  
 - token=AJD82JKSD82JKS91  
 - ref#AB12-CD34-EF56

Mobile numbers:  
 - +91-9876543210  
 - 98765 43210  
 - (555) 123-9999  
 - 001-202-555-0133

Sentences with punctuation:  
"He said, 'Regex is powerful!'", and she replied: "Yes—especially with lookaheads…".  
Wait... did he really mean *all* regex? Maybe! Maybe not.  
Some sentences include numbers like 123abc or abc123 or mixed-12-words.

Special characters & patterns:  
 ~!@#$%^&*()_+=-{}[]|\:;"'<>,.?/  
 Unicode tests → café, naïve, façade, coöperate.  
 Emoji tests: 😀😃😎🔥✨🎉.

Version strings:  
 - v1.0.0  
 - v2.3.10-beta  
 - version_2025.12  
 - APIv3

IP addresses to test:  
 - 192.168.1.1  
 - 10.0.0.255  
 - 255.255.255.255  
 - fe80::a00:27ff:fe4e:66a1

Misc identifiers:  
 - GSTIN: 22AAAAA0000A1Z5  
 - PAN: ABCDE1234F  
 - SSN: 123-45-6789  
 - UUID: 550e8400-e29b-41d4-a716-446655440000

Repeating-pattern tests:  
 hahahaha, abcabcabc, 111222333, ___---___, xyz...xyz???  

End of regex practice document.
"""



print("IP addresses")
re1 = re.findall(r"\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3}", text)
print(re1)

print("PAN numbers with alphanumeric values")
re2 = re.findall(r"\w{5}\d{4}\w{1}", text)
print(re2)

print("Proper PAN numbers")
re3 = re.findall(r"[A-Z][A-Z][A-Z][A-Z][A-Z]\d{4}[A-Z]", text)
print(re3)

print("Special characters set")
re4 = re.findall(re.escape(r"""~!@#$%^&*()_+=-{}[]|\:;"'<>,.?/ """), text)
print(re4)

text1 = "The rain in Spain"
re5 = re.compile(r"\AThe \w+") #\A returns true if the specified characters are in the beginning of the string
match = re5.search(text1)
print(match.start(), match.end()) #Gives the starting and the ending indices of the matched pattern
print(match.group())

print("++++++++++++++++++++++++")
re5 = re.compile(r"\w+ain\Z") #\A returns true if the specified characters are in the beginning of the string
match = re5.search(text1)
print(match.start(), match.end()) #Gives the starting and the ending indices of the matched pattern
print(match.group())

print("Splitting where there are comma or full stop")
text2 = "The,quick,brown,fox,jumped.over.the,lazy,dog"
print(re.split(r"\.|,", text2))

print("Splitting where there are non alphanumeric characters")
text3 = "On 12th Jan 2016, at 11:02 AM"
print(re.split(r"\W+", text3))

print("Splitting by space")
print(re.split(r"\s", text3))

print("Finding all the non space characters in the string")
print(re.findall(r"\S", text3))

print("Finding all double digits and replacing them with 15")
text4 = "The day was 29th February 2026"
text5 = re.sub(r"[0-9][0-9]", "15", text4, flags=re.IGNORECASE)
print(text5)

print("Finding all case insensitive ub and replacing them with special characters")
text6 = "Subject has booked Uber successfully, uBiquitously"
text7 = re.subn(r"ub", "*~#", text6, flags=re.IGNORECASE)
print(f"Number of times replacement was made = {text7[1]}")

print("Finding keywords in a string of sentences and printing those sentences")
text8 = """"He said, 'Regex is powerful!'", and she replied: "Yes—especially with lookaheads…".  
Wait... did he really mean *all* regex? Maybe! Maybe not.  
Some sentences especially especially include numbers like 123abc or abc123 or mixed-12-words."""
keywords = ["Maybe", "especially", "regex"]
sentences = re.split(r"\.|!|\?", text8)
# print(sentences)
for key in keywords:
    for sentence in sentences:
        if key in sentence:
            print(f"\n{key} found {re.subn(key, "found", re.escape(sentence), flags=re.IGNORECASE)[1]} times in sentence : \n{sentence}")

print("==============================================")
for key in keywords:
    print({sent : key for sent in re.split(r"\.|!|\?", text8, flags=re.IGNORECASE) if key in sent})





