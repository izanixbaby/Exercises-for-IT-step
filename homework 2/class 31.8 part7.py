# Dictionary 

# contains key and vaule pair 
# keys cannot be the same

md = {
    
    "name":"izan",
    "available": True,
    "my list":[1,2,3,4,5,6]
    }
md["name"] = "john" #replace
md["pass"]="kk1" #add
md.pop("my list")#remove
print(md)