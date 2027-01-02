/* Calculator for the /vegan/ page. Plain JavaScript, no dependencies. */
(function () {
  'use strict';

  /* kg CO2e per day at 2,000 kcal (Scarborough et al. 2023, Nature Food) */
  var DIET = { vegan: 2.47, low: 5.37, medium: 7.04, high: 10.24 };
  /* Global vertebrate estimate per year, one-for-one (Salazar 2021, ACE) */
  var ANIMALS_PER_YEAR = 105;
  var LAND_ANIMALS_PER_YEAR = 12;
  /* ~75% supply-elasticity adjustment for land meat (Norwood & Lusk 2011) */
  var LAND_ANIMALS_ADJ_PER_YEAR = 9;
  /* kg CO2e per Gothenburg - Frankfurt economy round trip (~1,760 km x 127 g/pkm; Larsson & Mansson 2024) */
  var FLIGHT_KG = 220;

  function compute(days, baseline) {
    var share = days / 7;
    var co2 = (DIET[baseline] - DIET.vegan) * 365 * share;
    return {
      co2Kg: co2,
      animals: ANIMALS_PER_YEAR * share,
      landAnimals: LAND_ANIMALS_PER_YEAR * share,
      landAnimalsAdj: LAND_ANIMALS_ADJ_PER_YEAR * share,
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

  function formatLandDetail(animals, land, landAdj) {
    if (animals === 0) { return '0 land animals'; }
    var r = Math.round(land);
    var rAdj = Math.round(landAdj);
    var noun = r === 1 ? 'land animal' : 'land animals';
    var adj = r === rAdj ? 'fewer after market effects' : '~' + rAdj + ' after market effects';
    return 'one-for-one; about ' + r + ' ' + noun + ' (' + adj + '), rest fish';
  }

  function formatFlights(n) {
    if (n === 0) { return '0'; }
    return 'about ' + n.toFixed(1);
  }

  var api = {
    compute: compute,
    formatCo2: formatCo2,
    formatAnimals: formatAnimals,
    formatLandDetail: formatLandDetail,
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
      animals.textContent = formatAnimals(r.animals);
      land.textContent = formatLandDetail(r.animals, r.landAnimals, r.landAnimalsAdj);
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
