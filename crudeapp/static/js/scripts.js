
  const form = document.getElementById("container");

  form.addEventListener("submit", function(event) {
    event.preventDefault(); 
    
    alert("form submitted successful");
    form.reset(); 
  });
