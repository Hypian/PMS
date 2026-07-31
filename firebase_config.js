// Firebase Config for Orioncare PMS System
// TODO: Replace with your actual Firebase config keys from the Firebase Console

const firebaseConfig = {
  apiKey: "AIzaSyCXO6A3kXZmZNr1bq5HGn81pCTAJea94RM",
  authDomain: "orioncare-87557.firebaseapp.com",
  projectId: "orioncare-87557",
  storageBucket: "orioncare-87557.firebasestorage.app",
  messagingSenderId: "882566980130",
  appId: "1:882566980130:web:025eba0a435a2b4456e07b"
};

// Initialize Firebase
if (typeof firebase !== 'undefined') {
  firebase.initializeApp(firebaseConfig);
  window.db = firebase.firestore();
  window.auth = firebase.auth();
}
