import { CapacitorConfig } from '@capacitor/cli';

const config: CapacitorConfig = {
  appId: 'com.hazhar.kurdtrip',
  appName: 'KurdTrip',
  webDir: 'dist',
  server: {
    androidScheme: 'https'
  }
};

export default config;