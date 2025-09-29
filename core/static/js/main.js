ment.addEventListener('DOMContentLoaded', () => {
const el = document.querySelector('.animate-pop');
if (el) {
el.style.willChange = 'transform, opacity';
}


// Simple client-side validation for the contact form
const form = document.getElementById('contactForm');
if (!form) return;


form.addEventListener('submit', (e) => {
const name = form.querySelector('#id_name');
const email = form.querySelector('#id_email');
const subject = form.querySelector('#id_subject');
const message = form.querySelector('#id_message');


// Basic required checks
let errs = [];
if (!name.value.trim()) errs.push('Name is required');
if (!email.value.trim() || !/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email.value)) errs.push('Valid email is required');
if (!subject.value.trim()) errs.push('Subject is required');
if (!message.value.trim()) errs.push('Message is required');


if (errs.length) {
e.preventDefault();
alert('Please fix:\n\n' + errs.join('\n'));
}
});
});