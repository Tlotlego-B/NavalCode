import java.io.*;

public class NavalCLI {

    public static void main(String[] args) {

        try {

            if (args.length == 0) {
                System.out.println("Please provide a command.");
                return;
            }

            ProcessBuilder pb;

            // find command
            if (args[0].equals("find")) {

                if (args.length < 2) {
                    System.out.println("Please provide a keyword.");
                    return;
                }

                pb = new ProcessBuilder(
                        "python",
                        "python/ai_engine.py",
                        "find",
                        args[1]
                );

            } else {

                // normal AI question
                pb = new ProcessBuilder(
                        "python",
                        "python/ai_engine.py",
                        args[0]
                );
            }

            pb.redirectErrorStream(true);

            Process process = pb.start();

            BufferedReader reader =
                    new BufferedReader(
                            new InputStreamReader(process.getInputStream())
                    );

            String line;

            while ((line = reader.readLine()) != null) {
                System.out.println(line);
            }

        } catch (Exception e) {
            e.printStackTrace();
        }
    }
}