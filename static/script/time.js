function updateclock(){
let date = new Date();
let hours = date.getHours();
let minutes = date.getMinutes();
let seconds = date.getSeconds();
let period = date.getHours()>=12?'PM':'AM';
if (hours>=12){
    hours=hours-12;

}

hours = hours<10?'0'+hours:hours;
minutes = minutes<10?'0'+minutes:minutes;
seconds = seconds<10?'0'+seconds:seconds;

document.querySelector('.hours').textContent=hours;
document.querySelector('.minutes').textContent=minutes;
document.querySelector('.seconds').textContent=seconds;
document.querySelector('.period').textContent=period;
 
}
setInterval(updateclock,1000);
updateclock();
