import { StatusBar, Image, ScrollView, StyleSheet, Text, View } from "react-native";
import { SafeAreaProvider, SafeAreaView } from "react-native-safe-area-context";

// Long list of hobbies so the body scrolls (Procedure, Step 6)
const HOBBIES = [
  "Playing basketball",
  "Reading books and manga",
  "Building side projects",
  "Photography",
  "Listening to music",
  "Hiking outdoors",
  "Cooking new recipes",
  "Playing chess",
];

export default function App() {
  return (
    <SafeAreaProvider>
      {/* Step 7: wrap the whole screen in SafeAreaView */}
      <SafeAreaView style={styles.screen}>
        <StatusBar barStyle="light-content" backgroundColor="#4F46E5" />

        {/* Step 5: HEADER — circular local image, name, course */}
        <View style={styles.header}>
          {/* Step 2: local image loaded with require() */}
          <Image
            source={require("./assets/profile.png")}
            style={styles.avatar}
          />
          <View style={styles.headerText}>
            <Text style={styles.name}>Juan Dela Cruz</Text>
            <Text style={styles.course}>BS Information Technology — 2nd Year</Text>
          </View>
        </View>

        {/* Step 5 + 6: BODY — a ScrollView with the long bio and hobbies */}
        <ScrollView
          style={styles.body}
          contentContainerStyle={styles.bodyContent}
        >
          {/* Step 1: name, course and a short bio made of View + Text */}
          <View style={styles.card}>
            <Text style={styles.sectionTitle}>Short Bio</Text>
            <Text style={styles.paragraph}>
              Hi! I&apos;m Juan, a BS Information Technology student who loves
              building small apps, playing basketball, and learning how mobile
              technology works.
            </Text>
          </View>

          {/* Step 3: online image loaded from a URL */}
          <View style={styles.card}>
            <Text style={styles.sectionTitle}>Online Image</Text>
            <Image
              source={{ uri: "https://picsum.photos/seed/profilecard/640/320" }}
              style={styles.onlineImage}
            />
            <Text style={styles.caption}>
              Cover photo loaded from the internet (source=&#123;&#123; uri &#125;&#125;&#125;).
            </Text>
          </View>

          <View style={styles.card}>
            <Text style={styles.sectionTitle}>About Me</Text>
            <Text style={styles.paragraph}>
              I am a second-year college student in Imus, Cavite. Ever since I
              wrote my first few lines of code in high school, I have been
              fascinated by how the apps on my phone are put together. Now I
              spend my time learning React Native, JavaScript, and interface
              design so I can build apps that people actually enjoy using.
            </Text>
            <Text style={styles.paragraph}>
              Outside of school you will find me on the basketball court with
              friends, snapping photos around the city, or hunting for new
              recipes to try in the kitchen. I also like joining online
              communities where developers share the projects they are working
              on, because seeing how other people solve problems gives me new
              ideas for my own work.
            </Text>
            <Text style={styles.paragraph}>
              My goal after graduation is to become a mobile developer and
              contribute to products used by many people. Until then, I keep
              practicing: one laboratory exercise, one small app, and one new
              concept at a time.
            </Text>
          </View>

          <View style={styles.card}>
            <Text style={styles.sectionTitle}>Hobbies</Text>
            {HOBBIES.map((hobby) => (
              <Text key={hobby} style={styles.hobby}>
                • {hobby}
              </Text>
            ))}
          </View>
        </ScrollView>

        {/* Step 5: FOOTER — stays at the bottom of the screen */}
        <View style={styles.footer}>
          <Text style={styles.footerText}>Profile Card — Laboratory 6</Text>
          <Text style={styles.footerSub}>
            React Native (Expo) · Layout and Display Components
          </Text>
        </View>
      </SafeAreaView>
    </SafeAreaProvider>
  );
}

/* Step 4: every style lives in StyleSheet.create() */
const styles = StyleSheet.create({
  screen: {
    flex: 1,
    backgroundColor: "#4F46E5",
  },
  header: {
    flexDirection: "row",
    alignItems: "center",
    justifyContent: "center",
    backgroundColor: "#4F46E5",
    paddingHorizontal: 16,
    paddingVertical: 16,
  },
  avatar: {
    width: 76,
    height: 76,
    borderRadius: 38,
    borderWidth: 3,
    borderColor: "#FFFFFF",
    backgroundColor: "#E0E7FF",
  },
  headerText: {
    flex: 1,
    marginLeft: 14,
  },
  name: {
    color: "#FFFFFF",
    fontSize: 22,
    fontWeight: "bold",
  },
  course: {
    color: "#C7D2FE",
    fontSize: 14,
    fontWeight: "600",
    marginTop: 4,
  },
  body: {
    flex: 1,
    backgroundColor: "#F1F5F9",
  },
  bodyContent: {
    padding: 16,
  },
  card: {
    backgroundColor: "#FFFFFF",
    borderRadius: 16,
    padding: 16,
    marginBottom: 14,
    shadowColor: "#0F172A",
    shadowOpacity: 0.08,
    shadowRadius: 8,
    shadowOffset: { width: 0, height: 3 },
    elevation: 2,
  },
  sectionTitle: {
    color: "#1E293B",
    fontSize: 16,
    fontWeight: "bold",
    marginBottom: 8,
  },
  paragraph: {
    color: "#475569",
    fontSize: 14,
    lineHeight: 21,
    marginBottom: 8,
  },
  onlineImage: {
    width: "100%",
    height: 160,
    borderRadius: 12,
    backgroundColor: "#E2E8F0",
  },
  caption: {
    color: "#94A3B8",
    fontSize: 12,
    marginTop: 8,
    textAlign: "center",
  },
  hobby: {
    color: "#334155",
    fontSize: 14,
    paddingVertical: 7,
    borderBottomWidth: 1,
    borderBottomColor: "#F1F5F9",
  },
  footer: {
    backgroundColor: "#1E293B",
    paddingHorizontal: 16,
    paddingVertical: 12,
    alignItems: "center",
    justifyContent: "center",
  },
  footerText: {
    color: "#FFFFFF",
    fontSize: 14,
    fontWeight: "600",
  },
  footerSub: {
    color: "#94A3B8",
    fontSize: 11,
    marginTop: 4,
  },
});
