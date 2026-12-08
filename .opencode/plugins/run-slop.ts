import { Plugin } from "@opencode/plugin";
import { spawn } from "node:child_process";
import { resolve } from "node:path";

type RunSlopInput = {
  path: string;
};

type RunSlopResult = {
  stdout: string;
  stderr: string;
  exitCode: number | null;
};

export default Plugin.define({
  id: "sloperator.run-slop",
  setup: async (ctx) => {
    const projectRoot = ctx.location.project.directory;

    await ctx.tool.transform((tools) => {
      tools.add({
        name: "run_slop",
        description:
          "Run a SlopLang file with Sloperator and return stdout, stderr, and exitCode as JSON.",
        input: {
          type: "object",
          properties: {
            path: {
              type: "string",
              description:
                "Path to the .slop file, relative to the project root or absolute.",
            },
          },
          required: ["path"],
          additionalProperties: false,
        },
        options: { codemode: false },
        execute: async (input) => {
          const { path } = input as RunSlopInput;
          const filePath = resolve(projectRoot, path);

          const result = await new Promise<RunSlopResult>((resolveResult) => {
            let stdout = "";
            let stderr = "";
            let settled = false;

            const finish = (exitCode: number | null, error?: Error) => {
              if (settled) return;
              settled = true;
              if (error) {
                stderr += error.message;
              }
              resolveResult({ stdout, stderr, exitCode });
            };

            const child = spawn(
              "uv",
              ["run", "--no-active", "sloperator.py", filePath],
              {
                cwd: projectRoot,
                stdio: ["ignore", "pipe", "pipe"],
              },
            );

            child.stdout?.setEncoding("utf8");
            child.stderr?.setEncoding("utf8");
            child.stdout?.on("data", (chunk: string) => {
              stdout += chunk;
            });
            child.stderr?.on("data", (chunk: string) => {
              stderr += chunk;
            });
            child.on("error", (error) => finish(null, error));
            child.on("close", (code) => finish(code));
          });

          return { content: JSON.stringify(result) };
        },
      });
    });
  },
});
