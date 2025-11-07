// Smooth scrolling for navigation links
document.querySelectorAll('a[href^="#"]').forEach(anchor => {
    anchor.addEventListener('click', function (e) {
        e.preventDefault();
        document.querySelector(this.getAttribute('href')).scrollIntoView({
            behavior: 'smooth'
        });
    });
});

// ELIMINAMOS EL SCRIPT DE STICKY HEADER YA QUE NO ES NECESARIO
// window.addEventListener('scroll', function() {
//      const header = document.querySelector('.header');
//      if (window.scrollY > 50) { // Adjust value as needed
//          header.classList.add('scrolled');
//      } else {
//          header.classList.remove('scrolled');
//      }
// });