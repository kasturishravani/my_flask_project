from flask import Flask
app=Flask(__name__)
@app.route("/")
def home():
  return """
  <html>
  <head>
   <body>
   <h1>Hello Rgukt</h2>
   </body>
   </head>
   </html> """
if __name__=='__main__':
  app.run(host='0.0.0.0',port=5000)
