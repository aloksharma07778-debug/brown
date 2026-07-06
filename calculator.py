from flask import Flask, render_template_string

app = Flask(__name__)

html = """
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Advanced Calculator</title>

<style>
body{
    margin:0;
    display:flex;
    justify-content:center;
    align-items:center;
    height:100vh;
    background:#0f172a;
    font-family:Arial,sans-serif;
}
.calculator{
    background:#1e293b;
    padding:20px;
    border-radius:15px;
    box-shadow:0 0 20px rgba(0,0,0,.4);
    width:350px;
}
#display{
    width:100%;
    height:60px;
    font-size:28px;
    text-align:right;
    margin-bottom:15px;
    border:none;
    border-radius:10px;
    padding:10px;
    box-sizing:border-box;
}
.grid{
    display:grid;
    grid-template-columns:repeat(4,1fr);
    gap:10px;
}
button{
    height:60px;
    font-size:22px;
    border:none;
    border-radius:10px;
    cursor:pointer;
    background:#334155;
    color:white;
    transition:.2s;
}
button:hover{
    background:#475569;
}
.equal{
    background:#16a34a;
}
.equal:hover{
    background:#15803d;
}
.clear{
    background:#dc2626;
}
.clear:hover{
    background:#b91c1c;
}
</style>
</head>

<body>

<div class="calculator">
<input type="text" id="display" readonly>

<div class="grid">
<button class="clear" onclick="clr()">C</button>
<button onclick="del()">⌫</button>
<button onclick="add('%')">%</button>
<button onclick="add('/')">÷</button>

<button onclick="add('7')">7</button>
<button onclick="add('8')">8</button>
<button onclick="add('9')">9</button>
<button onclick="add('*')">×</button>

<button onclick="add('4')">4</button>
<button onclick="add('5')">5</button>
<button onclick="add('6')">6</button>
<button onclick="add('-')">−</button>

<button onclick="add('1')">1</button>
<button onclick="add('2')">2</button>
<button onclick="add('3')">3</button>
<button onclick="add('+')">+</button>

<button onclick="add('0')">0</button>
<button onclick="add('.')">.</button>
<button onclick="sqrt()">√</button>
<button class="equal" onclick="calculate()">=</button>

<button onclick="square()">x²</button>
<button onclick="power()">xʸ</button>
<button onclick="sin()">sin</button>
<button onclick="cos()">cos</button>

<button onclick="tan()">tan</button>
<button onclick="log()">log</button>
<button onclick="pi()">π</button>
<button onclick="e()">e</button>
</div>

</div>

<script>

const display=document.getElementById("display");

function add(v){
display.value+=v;
}

function clr(){
display.value="";
}

function del(){
display.value=display.value.slice(0,-1);
}

function calculate(){
try{
display.value=eval(display.value);
}catch{
display.value="Error";
}
}

function sqrt(){
display.value=Math.sqrt(eval(display.value));
}

function square(){
display.value=Math.pow(eval(display.value),2);
}

function power(){
let p=prompt("Enter Power");
if(p!=null)
display.value=Math.pow(eval(display.value),Number(p));
}

function sin(){
display.value=Math.sin(eval(display.value)*Math.PI/180).toFixed(6);
}

function cos(){
display.value=Math.cos(eval(display.value)*Math.PI/180).toFixed(6);
}

function tan(){
display.value=Math.tan(eval(display.value)*Math.PI/180).toFixed(6);
}

function log(){
display.value=Math.log10(eval(display.value)).toFixed(6);
}

function pi(){
display.value+=Math.PI;
}

function e(){
display.value+=Math.E;
}

document.addEventListener("keydown",function(event){

if((event.key>='0' && event.key<='9') ||
['+','-','*','/','.','%','(',')'].includes(event.key)){
display.value+=event.key;
}

if(event.key==="Enter"){
event.preventDefault();
calculate();
}

if(event.key==="Backspace"){
del();
}

if(event.key==="Escape"){
clr();
}

});

</script>

</body>
</html>
"""

@app.route("/")
def home():
    return render_template_string(html)

if __name__ == "__main__":
    app.run(debug=True)