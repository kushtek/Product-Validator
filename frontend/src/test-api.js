// Simple API test script
const testAPI = async () => {
  try {
    console.log('Testing API connection...');
    
    const response = await fetch('http://localhost:8000/api/health/', {
      method: 'GET',
      headers: {
        'Content-Type': 'application/json',
      },
    });
    
    console.log('Response status:', response.status);
    console.log('Response headers:', response.headers);
    
    if (response.ok) {
      const data = await response.json();
      console.log('✅ API Connection Successful!');
      console.log('Response data:', data);
    } else {
      console.log('❌ API Response Error:', response.status, response.statusText);
    }
  } catch (error) {
    console.log('❌ API Connection Failed:', error.message);
    console.log('Error details:', error);
  }
};

// Run the test
testAPI();
