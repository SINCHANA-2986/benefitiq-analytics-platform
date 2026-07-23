const BASE_URL = "http://127.0.0.1:8000";

export async function getCustomer(customerId) {
  const response = await fetch(`${BASE_URL}/customers/${customerId}`);

  if (!response.ok) {
    throw new Error("Customer not found");
  }

  return await response.json();
}

export async function getPrediction(customerId) {
  const response = await fetch(
    `${BASE_URL}/analytics/predict/${customerId}`
  );

  if (!response.ok) {
    throw new Error("Prediction failed");
  }

  return await response.json();
}

export async function getSummary() {
  const response = await fetch(
    `${BASE_URL}/analytics/summary`
  );

  return await response.json();
}

export async function getRecommendations() {
  const response = await fetch(
    `${BASE_URL}/recommendations`
  );

  return await response.json();
}

export async function downloadCustomerReport(customerId) {
  const response = await fetch(
    `${BASE_URL}/reports/customer/${customerId}`
  );

  if (!response.ok) {
    throw new Error("Failed to download report");
  }

  return await response.blob();
}