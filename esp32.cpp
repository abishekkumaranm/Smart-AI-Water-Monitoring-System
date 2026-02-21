#include <WiFi.h>
#include <HTTPClient.h>
#include <OneWire.h>
#include <DallasTemperature.h>
#include <ArduinoJson.h>

#define TDS_PIN 34
#define TURBIDITY_PIN 35
#define ONE_WIRE_BUS 4

const char* ssid = "YOUR_WIFI_NAME";
const char* password = "YOUR_WIFI_PASSWORD";
const char* serverUrl = "http://10.10.11.224:8000/data";

OneWire oneWire(ONE_WIRE_BUS);
DallasTemperature sensors(&oneWire);

unsigned long lastSendTime = 0;
const unsigned long interval = 30000;

// WIFI
void connectWiFi() {
  Serial.println("Connecting to WiFi...");
  WiFi.begin(ssid, password);

  while (WiFi.status() != WL_CONNECTED) {
    delay(500);
    Serial.print(".");
  }

  Serial.println("\nWiFi Connected!");
  Serial.println(WiFi.localIP());
}

// PH ESTIMATION
float estimatePH(float tds, float turbidity, float temp) {
  float ph = 7.0;
  ph += (tds / 1500.0);
  ph -= (turbidity / 20.0);
  ph += ((temp - 25.0) / 100.0);
  return ph;
}

float readTDS() {
  int raw = analogRead(TDS_PIN);
  float voltage = raw * (3.3 / 4095.0);
  return voltage * 500;
}

float readTurbidity() {
  int raw = analogRead(TURBIDITY_PIN);
  float voltage = raw * (3.3 / 4095.0);
  return (3.3 - voltage) * 300;
}

void setup() {
  Serial.begin(115200);
  sensors.begin();
  connectWiFi();
}

void loop() {

  if (WiFi.status() != WL_CONNECTED) {
    connectWiFi();
  }

  if (millis() - lastSendTime > interval) {

    sensors.requestTemperatures();
    float temperature = sensors.getTempCByIndex(0);

    if (temperature == -127.00) {
      Serial.println("Temperature sensor error!");
      temperature = 25.0;
    }

    float tds = readTDS();
    float turbidity = readTurbidity();

    tds = max(0.0, tds);
    turbidity = max(0.0, turbidity);

    float ph = estimatePH(tds, turbidity, temperature);

    StaticJsonDocument<256> doc;
    doc["tds"] = tds;
    doc["turbidity"] = turbidity;
    doc["temperature"] = temperature;
    doc["ph"] = ph;

    String json;
    serializeJson(doc, json);

    HTTPClient http;
    http.begin(serverUrl);
    http.addHeader("Content-Type", "application/json");

    int httpResponseCode = http.POST(json);

    Serial.println("----- WATER DATA -----");
    Serial.println(json);

    if (httpResponseCode > 0) {
      Serial.print("Server Response: ");
      Serial.println(httpResponseCode);
    } else {
      Serial.print("Error: ");
      Serial.println(http.errorToString(httpResponseCode));
    }

    http.end();
    lastSendTime = millis();
  }
}
