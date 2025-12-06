import { View, Text, TextInput, TouchableOpacity, Image, StyleSheet } from "react-native";
import { router } from "expo-router";

export default function RegisterScreen() {
  return (
    <View style={styles.container}>
      <Text style={styles.title}>Be Aware</Text>

      <View style={styles.card}>
        <Text style={styles.cardTitle}>Registro</Text>

        <Image
          source={{ uri: "https://cdn-icons-png.flaticon.com/512/847/847969.png" }}
          style={styles.avatar}
        />

        {/* Campos */}
        <TextInput style={styles.input} placeholder="Nombre" placeholderTextColor="#888" />
        <TextInput style={styles.input} placeholder="Apellido" placeholderTextColor="#888" />
        <TextInput style={styles.input} placeholder="Correo Electronico" placeholderTextColor="#888" />
        <TextInput
          style={styles.input}
          placeholder="Contraseña"
          secureTextEntry
          placeholderTextColor="#888"
        />
        <TextInput
          style={styles.input}
          placeholder="Confirmar Contraseña"
          secureTextEntry
          placeholderTextColor="#888"
        />

        <TouchableOpacity style={styles.button}>
          <Text style={styles.buttonText}>Regístrate</Text>
        </TouchableOpacity>

        <TouchableOpacity onPress={() => router.push("/auth/login")}>
          <Text style={styles.link}>¿Ya tienes una cuenta?</Text>
        </TouchableOpacity>
      </View>

      <Text style={styles.footer}>Be Happy :)</Text>
    </View>
  );
}

const styles = StyleSheet.create({
  container: {
    flex: 1,
    backgroundColor: "#F6F6FA",
    alignItems: "center",
    justifyContent: "center",
    paddingHorizontal: 20,
  },
  title: {
    fontSize: 32,
    fontWeight: "bold",
    color: "#4A2C82",
    marginBottom: 10,
  },
  card: {
    width: "100%",
    maxWidth: 350,
    backgroundColor: "#fff",
    borderRadius: 20,
    padding: 25,
    alignItems: "center",
    shadowColor: "#000",
    shadowOpacity: 0.1,
    shadowRadius: 6,
    elevation: 5,
  },
  cardTitle: {
    fontSize: 20,
    fontWeight: "600",
    color: "#333",
    marginBottom: 10,
  },
  avatar: {
    width: 60,
    height: 60,
    marginBottom: 20,
  },
  input: {
    width: "100%",
    backgroundColor: "#E5E5E5",
    padding: 12,
    borderRadius: 12,
    marginVertical: 6, // <-- 🔥 MÁS ESPACIO AQUÍ
  },
  button: {
    width: "100%",
    backgroundColor: "#5C34A0",
    paddingVertical: 14,
    borderRadius: 12,
    alignItems: "center",
    marginTop: 10,
  },
  buttonText: {
    color: "#fff",
    fontWeight: "600",
  },
  link: {
    color: "#777",
    marginTop: 12,
  },
  footer: {
    marginTop: 20,
    color: "#6A4FBF",
    fontWeight: "500",
  },
});
