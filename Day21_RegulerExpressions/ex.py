import re

'''

find all
match
search
sub 
fullmatch
'''

# res=re.search('world','Hello world how do you do')
# print(res)
# print(res.span())
# print(res.group())

# res1=re.sub('world','Guys','Hello world how do you do')
# print(res1)

# res2=re.match('python','is easy to learn')
# print(res2)

# res3=re.findall('is','is it raining outside yes it is is there any chance is it going to stop')
# print(res3)

# res4=re.fullmatch('Hello World','Hello World')
# print(res4)

'''
special charters
() exact
[] group
^ string starting/on this
$ end of the string
'''

'''
+ one or more
* zero or more
? zero or one
{n} exact number
{m,n} variable length from m to n
(n|m) n or m
'''
res=re.fullmatch(r'^[\w\d\W\.]+@[\w]+\.(com|in)$','example@gmail.com')
print(res)

'''
\w word char
\W non-word char
\d digits
\D non-dgits
\. dot
\s spaces
\S non-spaces
'''
