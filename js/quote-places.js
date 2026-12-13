// Preserve the keys used by routing and GA4. Only Formspree sees the human-readable labels.
(() => {
  'use strict'
  const form = document.querySelector('#quote-form, #signals-quote-form')
  if (!form) return
  const messages = {
    en: ['Enter the loading place.', 'Enter the unloading place.'],
    tr: ['Lütfen yükleme yerini girin.', 'Lütfen boşaltma yerini girin.'],
    et: ['Sisesta laadimiskoht.', 'Sisesta mahalaadimiskoht.'],
    de: ['Bitte geben Sie die Beladestelle an.', 'Bitte geben Sie die Entladestelle an.'],
    fr: ['Indiquez le lieu de chargement.', 'Indiquez le lieu de déchargement.'],
    ru: ['Укажите место погрузки.', 'Укажите место выгрузки.'],
    ar: ['يرجى إدخال مكان التحميل.', 'يرجى إدخال مكان التفريغ.'],
    pl: ['Podaj miejsce załadunku.', 'Podaj miejsce rozładunku.'],
    it: ['Indica il luogo di carico.', 'Indica il luogo di scarico.'],
    es: ['Indica el lugar de carga.', 'Indica el lugar de descarga.']
  }
  const errors = messages[document.documentElement.lang] || messages.en
  const fields = []
  for (const key of ['origin','destination','destination_city']) {
    const field = form.elements.namedItem(key)
    const label = field?.labels?.[0]?.textContent.trim()
    if (!label) continue
    const message = label === 'Warehouse Location' ? 'Enter the warehouse location.'
      : field.tagName === 'SELECT' ? 'Select the unloading country.'
      : errors[key === 'origin' ? 0 : 1]
    const clear = () => field.setCustomValidity('')
    field.addEventListener('invalid', () => {
      if (field.validity.valueMissing) field.setCustomValidity(message)
    })
    field.addEventListener('input', clear)
    field.addEventListener('change', clear)
    fields.push({key, label, clear})
  }
  const clearErrors = () => fields.forEach(({clear}) => clear())
  form.addEventListener('reset', clearErrors)
  // Programmatic route presets and swaps do not fire input/change.
  document.addEventListener('click', event => {
    if (event.target.closest('[data-quote], [data-quote-destination], .swap-route')) clearErrors()
  }, true)

  // Also runs for the JSON form, which serializes new FormData(form).
  form.addEventListener('formdata', ({formData}) => {
    for (const {key, label} of fields) {
      if (!formData.has(key)) continue
      formData.set(label, formData.get(key))
      formData.delete(key)
    }
  })
})()
