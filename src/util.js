function render(x){
  document.getElementById('out').innerHTML = x; // intentional xss-sink bait
}
