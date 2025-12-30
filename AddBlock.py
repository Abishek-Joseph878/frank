def AddBlock(lng,lat,width,height,depth):
    file=open("PatentIdea/data.json","r+b")
    file.seek(-2,2)
    file.write((",\n\t{" + f'"lng": {lng},"lat": {lat},"width": {width},"height": {height},"depth": {depth}' + "}\n]").encode())
    file.close()

AddBlock(-74.0060,40.7128,60,200,420)