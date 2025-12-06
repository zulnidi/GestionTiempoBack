import { View, Text, TextInput, StyleSheet, TouchableOpacity } from "react-native";
import { router } from "expo-router";

export default function LoginScreen() {
  return (
    <View style={styles.container}>
      <Text style={styles.title}>Be Aware</Text>

      <View style={styles.card}>
        <Text style={styles.welcome}>Bienvenido de nuevo</Text>

        <Text style={styles.icon}>🔒</Text>

        <TextInput
          style={styles.input}
          placeholder="Correo Electronico"
          placeholderTextColor="#999"
        />

        <TextInput
          style={styles.input}
          placeholder="Contraseña"
          placeholderTextColor="#999"
          secureTextEntry
        />

        <Text style={styles.forgot}>¿Olvidaste tu contraseña?</Text>

        <TouchableOpacity
          style={styles.button}
          onPress={() => router.replace("/(tabs)")}
        >
          <Text style={styles.buttonText}>Iniciar Sesión</Text>
        </TouchableOpacity>

        <View style={styles.registerContainer}>
          <Text style={styles.noAccount}>¿No tienes cuenta?</Text>
          <TouchableOpacity onPress={() => router.push("/auth/register")}>
            <Text style={styles.register}>Regístrate aquí</Text>
          </TouchableOpacity>
        </View>
      </View>

      <Text style={styles.footer}>Be Happy :)</Text>
    </View>
  );
}

const styles = StyleSheet.create({
  container: {
    flex: 1,
    backgroundColor: "#F4F5F9",
    justifyContent: "center",
    alignItems: "center",
    paddingHorizontal: 20,
  },
  title: {
    fontSize: 32,
    fontWeight: "700",
    marginBottom: 20,
    color: "#532E8A",
  },
  card: {
    width: "100%",
    backgroundColor: "#FFFFFF",
    padding: 25,
    borderRadius: 20,
    shadowColor: "#000",
    shadowOpacity: 0.1,
    shadowRadius: 10,
    elevation: 4,
    alignItems: "center",
  },
  welcome: {
    fontSize: 20,
    fontWeight: "600",
    marginBottom: 20,
  },
  icon: {
    fontSize: 40,
    marginBottom: 20,
  },
  input: {
    width: "100%",
    backgroundColor: "#EFEFEF",
    borderRadius: 10,
    padding: 12,
    marginBottom: 15,
    fontSize: 16,
  },
  forgot: {
    alignSelf: "flex-end",
    fontSize: 13,
    color: "#666",
    marginBottom: 15,
  },
  button: {
    width: "100%",
    backgroundColor: "#532E8A",
    padding: 14,
    borderRadius: 10,
    alignItems: "center",
    marginBottom: 20,
  },
  buttonText: {
    color: "#FFF",
    fontSize: 16,
    fontWeight: "600",
  },
  registerContainer: {
    flexDirection: "row",
    gap: 5,
  },
  noAccount: {
    fontSize: 14,
    color: "#333",
  },
  register: {
    fontSize: 14,
    color: "#532E8A",
    textDecorationLine: "underline",
  },
  footer: {
    marginTop: 20,
    fontSize: 12,
    color: "#888",
  },
});
