<!DOCTYPE html>
<html>
<head>
<title>Cardiac Risk Prediction System</title>

<style>
body{font-family:Arial;background:#f4f6f8;margin:0;text-align:center;}
.page{display:none;padding:40px;}
.box{background:#fff;padding:25px;width:300px;margin:auto;border-radius:10px;box-shadow:0 0 10px #ccc;}
input{width:90%;padding:10px;margin:8px 0;}
button{padding:10px 20px;background:#1976d2;color:white;border:none;border-radius:5px;margin:5px;}
.logout{background:#d9534f;}
iframe{width:100%;height:100vh;border:none;}
a{color:#1976d2;cursor:pointer;}
</style>
</head>

<body>

<!-- LOGIN -->
<div id="login" class="page">
<div class="box">
<h2>Login</h2>
<input id="luser" placeholder="Username">
<input id="lpass" type="password" placeholder="Password">
<button onclick="login()">Login</button>
<p>No account? <a onclick="show('signup')">Signup</a></p>
</div>
</div>

<!-- SIGNUP -->
<div id="signup" class="page">
<div class="box">
<h2>Signup</h2>
<input id="suser" placeholder="Username">
<input id="spass" type="password" placeholder="Password">
<button onclick="signup()">Create Account</button>
<p><a onclick="show('login')">Back to Login</a></p>
</div>
</div>

<!-- WELCOME -->
<div id="welcome" class="page">
<h1>Welcome</h1>
<button onclick="show('predict')">Predict Now</button>
<button class="logout" onclick="logout()">Logout</button>
</div>

<!-- PREDICT (loads your page) -->
<div id="predict" class="page">
<button class="logout" onclick="logout()">Logout</button>
<iframe src="cardiac.html"></iframe>
</div>

<script>
function show(page){
document.querySelectorAll('.page').forEach(p=>p.style.display='none');
document.getElementById(page).style.display='block';
}

function signup(){
localStorage.setItem("user",document.getElementById("suser").value);
localStorage.setItem("pass",document.getElementById("spass").value);
alert("Signup Successful! Please Login.");
show('login');
}

function login(){
if(document.getElementById("luser").value===localStorage.getItem("user") &&
document.getElementById("lpass").value===localStorage.getItem("pass")){
alert("Login Successful");
show('welcome');
}else{
alert("Invalid Login");
}
}

function logout(){
alert("You have logged out successfully. If you want to login you can login again.");
show('login');
}

show('login');
</script>

</body>
</html> 