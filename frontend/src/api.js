import axios from "axios";

export const checkDocument = async (pdf, rules) => {
  const form = new FormData();
  form.append("pdf", pdf);
  form.append("rule1", rules[0] || "");
  form.append("rule2", rules[1] || "");
  form.append("rule3", rules[2] || "");

  const res = await axios.post("http://localhost:8001/check", form, {
    headers: { "Content-Type": "multipart/form-data" },
  });

  return res.data;
};
