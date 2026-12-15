/* Lead engine settings for The Manufacturing House.
 *
 * endpoint: where enquiry forms are sent. Leave empty and the form hands the
 *   visitor a pre-filled email and WhatsApp message instead (nothing is stored).
 *   To store every lead in a Google Sheet and get an email for each one, deploy
 *   tools/lead/google-apps-script.gs as a web app and paste its /exec URL here.
 */
window.TMH_LEAD = {
  endpoint: '',
  email: 'contact@lal10.com',
  wa: '919167106930'
};
