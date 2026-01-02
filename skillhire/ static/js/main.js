const i = document.getElementById("searchInput");
const r = document.getElementById("results");

if(i){
  i.onkeyup = () => {
    fetch(`/search/?q=${i.value}`)
    .then(res=>res.json())
    .then(data=>{
      r.innerHTML = data.jobs.join("<br>");
    });
  }
}

// MOBILE MENU
const burger = document.getElementById("burger");
const navLinks = document.querySelector(".nav-links");

if(burger){
  burger.onclick = () => {
    navLinks.classList.toggle("open");
  };
}

// PROFILE DROPDOWN
const profileBtn = document.getElementById("profileBtn");
const profileWrap = document.querySelector(".profile-wrap");

if(profileBtn){
  profileBtn.onclick = () => {
    profileWrap.classList.toggle("show");
  };
}

// ACTIVE LINK
const links = document.querySelectorAll(".nav-links a");
links.forEach(link=>{
  if(link.href === window.location.href){
    link.classList.add("active");
  }
});
document.getElementById("burger")?.addEventListener("click",()=>{
  document.querySelector(".nav-links").classList.toggle("open");
});

document.getElementById("profileBtn")?.addEventListener("click",()=>{
  document.querySelector(".profile-wrap").classList.toggle("show");
});
