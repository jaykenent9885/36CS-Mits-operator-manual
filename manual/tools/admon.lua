local labels = {danger="DANGER", warning="WARNING", caution="CAUTION", note="NOTE", important="IMPORTANT"}
function Div(el)
  for _, c in ipairs(el.classes) do
    local lab = labels[c]
    if lab then
      local head = pandoc.Para({pandoc.Strong({pandoc.Str(lab)})})
      table.insert(el.content, 1, head)
      if FORMAT:match("docx") then
        el.attributes["custom-style"] = "Callout " .. lab:sub(1,1) .. lab:sub(2):lower()
        return el
      end
      el.classes:insert("callout")
      return el
    end
  end
  if FORMAT:match("docx") and (el.classes:includes("columns") or el.classes:includes("column")) then
    return el.content
  end
end
