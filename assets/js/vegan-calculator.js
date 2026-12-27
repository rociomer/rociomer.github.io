/* Calculator for the /vegan/ page. Plain JavaScript, no dependencies. */
(function () {
  'use strict';

  /* kg CO2e per day at 2,000 kcal (Scarborough et al. 2023, Nature Food) */
  var DIET = { vegan: 2.47, low: 5.37, medium: 7.04, high: 10.24 };
  /* UK estimate, animals per year (Animal Charity Evaluators) */
  var ANIMALS_PER_YEAR = 175;
  var LAND_ANIMALS_PER_YEAR = 20;
  /* same estimate adjusted for market effects (elasticity) */
  var ANIMALS_ADJ_LOW = 24;
  var ANIMALS_ADJ_HIGH = 110;
  /* kg CO2e per Gothenburg - Frankfurt economy round trip */
  var FLIGHT_KG = 300;

  function compute(days, baseline) {
    var share = days / 7;
    var co2 = (DIET[baseline] - DIET.vegan) * 365 * share;
    return {
      co2Kg: co2,
      animals: ANIMALS_PER_YEAR * share,
      animalsLow: ANIMALS_ADJ_LOW * share,
      animalsHigh: ANIMALS_ADJ_HIGH * share,
      landAnimals: LAND_ANIMALS_PER_YEAR * share,
      flights: co2 / FLIGHT_KG
    };
  }

  function group(n) {
    return String(n).replace(/\B(?=(\d{3})+(?!\d))/g, ',');
  }

  function formatCo2(kg) {
    if (kg === 0) { return '0 kg'; }
    var rounded = Math.round(kg / 10) * 10;
    if (rounded >= 1000) {
      return 'about ' + (rounded / 1000).toFixed(1) + ' t (' + group(rounded) + ' kg)';
    }
    return 'about ' + group(rounded) + ' kg';
  }

  function formatAnimals(n) {
    if (n === 0) { return '0'; }
    return 'about ' + group(Math.round(n / 5) * 5);
  }

  function formatAnimalRange(low, high) {
    if (high === 0) { return '0'; }
    return 'about ' + Math.round(low) + ' to ' + Math.round(high);
  }

  function formatUpper(animals, land) {
    if (animals === 0) { return '0 counted one-for-one'; }
    var r = Math.round(land);
    return 'up to ' + formatAnimals(animals) + ' counted one-for-one, about ' + r + ' of them land animal' + (r === 1 ? '' : 's');
  }

  function formatLand(n) {
    if (n === 0) { return 'of which 0 land animals'; }
    var r = Math.round(n);
    return 'of which about ' + r + ' land animal' + (r === 1 ? '' : 's');
  }

  function formatFlights(n) {
    if (n === 0) { return '0'; }
    return 'about ' + n.toFixed(1);
  }

  var api = {
    compute: compute,
    formatCo2: formatCo2,
    formatAnimals: formatAnimals,
    formatAnimalRange: formatAnimalRange,
    formatUpper: formatUpper,
    formatLand: formatLand,
    formatFlights: formatFlights
  };

  if (typeof module !== 'undefined' && module.exports) {
    module.exports = api;
  }
  if (typeof document === 'undefined') { return; }

  function init() {
    var slider = document.getElementById('vegan-days');
    var select = document.getElementById('vegan-baseline');
    if (!slider || !select) { return; }
    var daysOut = document.getElementById('vegan-days-out');
    var co2 = document.getElementById('vegan-co2');
    var animals = document.getElementById('vegan-animals');
    var land = document.getElementById('vegan-land');
    var flights = document.getElementById('vegan-flights');

    function update() {
      var days = parseInt(slider.value, 10);
      var r = compute(days, select.value);
      daysOut.textContent = days;
      slider.setAttribute('aria-valuetext', days + (days === 1 ? ' vegan day' : ' vegan days') + ' per week');
      co2.textContent = formatCo2(r.co2Kg);
      animals.textContent = formatAnimalRange(r.animalsLow, r.animalsHigh);
      land.textContent = formatUpper(r.animals, r.landAnimals);
      flights.textContent = formatFlights(r.flights);
    }

    slider.addEventListener('input', update);
    slider.addEventListener('change', update);
    select.addEventListener('change', update);
    update();
  }

  if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', init);
  } else {
    init();
  }
})();
