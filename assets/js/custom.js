$(function () {
		
	var filterList = {
	
		init: function () {
		
			// https://mixitup.kunkalabs.com/
			$('#gallery').mixItUp({
				selectors: {
  			  target: '.gallery-item',
  			  filter: '.filter'	
  		  },
  		  load: {
    		  filter: '.upcoming-events' // show all items on page load.
    		}     
			});								
		
		}

	};
	
	// Filter ALL the things
	filterList.init();
	
});
let count = document.querySelectorAll(".count")
let arr = Array.from(count)



arr.map(function(item){
  let startnumber = 0

  function counterup(){
  startnumber++
  item.innerHTML= startnumber
   
  if(startnumber == item.dataset.number){
      clearInterval(stop)
  }
}

let stop =setInterval(function(){
  counterup()
},50)

});
// script.js
  const tabs = document.querySelectorAll('.vertical-tabs li');
  const wraps = document.querySelectorAll('.hero-interactive-wrap');

  function filterByCategory(cat) {
    wraps.forEach(wrap => {
      wrap.style.display = (wrap.getAttribute('data-cat') === cat) ? 'block' : 'none';
    });
  }

  // Initial default selection
  filterByCategory('explore');

  tabs.forEach(tab => {
    tab.addEventListener('mouseover', () => {
      const cat = tab.getAttribute('data-cat');

      tabs.forEach(t => t.classList.remove('active'));
      tab.classList.add('active');

      filterByCategory(cat);
    });
  });

  // Optional: Reset all on mouse leave
  document.querySelector('.vertical-tabs').addEventListener('mouseleave', () => {
    tabs.forEach(t => t.classList.remove('active'));
    filterByCategory('explore'); // Reset to default
    tabs[0].classList.add('active'); // Reset tab active state
  });
