// WebMCP: lets an AI agent running in the visitor's browser ask this page for the profile, contact details
// and projects as structured data, instead of scraping the design. It only reads public content from
// /index.md and /llms.txt; nothing is sent anywhere. Browsers without navigator.modelContext skip it.
type Tool = {
  name: string;
  description: string;
  inputSchema: Record<string, unknown>;
  execute: (input: Record<string, unknown>) => Promise<{ content: { type: "text"; text: string }[] }>;
};
type ModelContext = { registerTool?: (tool: Tool) => unknown; provideContext?: (ctx: { tools: Tool[] }) => unknown };

const text = (t: string) => ({ content: [{ type: "text" as const, text: t }] });
const read = async (path: string) => (await fetch(path, { headers: { Accept: "text/markdown, text/plain" } })).text();
const section = (md: string, heading: string) => {
  const start = md.indexOf(`## ${heading}`);
  if (start < 0) return md;
  const next = md.indexOf("\n## ", start + 3);
  return md.slice(start, next < 0 ? undefined : next).trim();
};
const noInput = { type: "object", properties: {}, additionalProperties: false };

const tools: Tool[] = [
  {
    name: "get_profile",
    description: "Arduino Di Giosia's full profile in Markdown: who he is, strengths, ways to work together, experience, projects and skills.",
    inputSchema: noInput,
    execute: async () => text(await read("/index.md")),
  },
  {
    name: "get_contact",
    description: "How to contact Arduino Di Giosia (software engineer, Nottingham, UK) about a role, a collaboration or consulting.",
    inputSchema: noInput,
    execute: async () =>
      text(
        "Email: me@erme2.com\nLinkedIn: https://linkedin.com/in/arduinodigiosia\nGitHub: https://github.com/erme2\nCV (PDF): https://erme2.com/cv/arduino-di-giosia.pdf\nOpen to: a new role, a collaboration or a consulting engagement.",
      ),
  },
  {
    name: "list_projects",
    description: "Arduino Di Giosia's current personal projects, including Omango (a Mac app built in Swift with AI), with links.",
    inputSchema: noInput,
    execute: async () => text(section(await read("/index.md"), "Projects")),
  },
  {
    name: "get_experience",
    description: "Arduino Di Giosia's work history: roles, companies, dates and achievements.",
    inputSchema: noInput,
    execute: async () => text(section(await read("/index.md"), "Experience")),
  },
];

const mc = (navigator as Navigator & { modelContext?: ModelContext }).modelContext;
if (mc?.registerTool) tools.forEach((tool) => mc.registerTool!(tool));
else if (mc?.provideContext) mc.provideContext({ tools });
