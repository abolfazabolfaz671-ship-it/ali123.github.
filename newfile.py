<!DOCTYPE html>
<html>
<head>
<meta charset="UTF-8">
<title>System Alert</title>
<style>
body{
background:black;
color:#00ff00;
font-family:monospace;
text-align:center;
padding-top:50px;
overflow:hidden;
}
h1{
font-size:40px;
animation: blink 1s infinite;
}
@keyframes blink{
50%{opacity:0;}
}
</style>
</head>
<body>

<h1>⚠ YOU HAVE BEEN HACKED ⚠</h1>
<div id="text"></div>

<audio id="alarm" autoplay loop>
<source src="https://actions.google.com/sounds/v1/alarms/alarm_clock.ogg" type="audio/ogg">
</audio>

<script>

let lines = [
"Accessing device...",
"Stealing photos...",
"Uploading contacts...",
"Tracking location...",
"████████████ 100%",
"",
"DEVICE COMPROMISED",
"",
"Just kidding 😎",
"This is only a prank website."
];

let i = 0;
let text = document.getElementById("text");

function typeLine(){
if(i < lines.length){
text.innerHTML += lines[i] + "<br>";
i++;
setTimeout(typeLine, 800);
}
}

typeLine();

</script>

</body>
</html>