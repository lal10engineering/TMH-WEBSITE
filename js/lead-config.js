/* Lead engine settings for The Manufacturing House.
 *
 * endpoint: where enquiry forms are sent. Leave empty and the form hands the visitor a pre-filled
 *   email and WhatsApp message instead (nothing is stored). To store every lead in a Google Sheet,
 *   score it and auto-reply in the buyer's language, deploy tools/lead/google-apps-script.gs as a
 *   web app and paste its /exec URL here.
 * ga4: Google Analytics 4 measurement id, e.g. 'G-XXXXXXXXXX'. When set, visitors see a consent
 *   banner and Analytics loads only after they accept.
 * adsId / adsConversion: Google Ads tag id ('AW-123456789') and the conversion's send_to value
 *   ('AW-123456789/AbCdEf'), fired on every submitted enquiry. Both need ga4 and consent.
 */
window.TMH_LEAD = {
  endpoint: '/api/lead',
  email: 'contact@lal10.com',
  wa: '918586052969',
  ga4: '',
  adsId: '',
  adsConversion: ''
};
