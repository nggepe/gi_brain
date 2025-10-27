/** @odoo-module **/

import { patch } from "@web/core/utils/patch";
import { FormRenderer } from "@web/views/form/form_renderer";
import { onMounted, mount } from "@odoo/owl";
import { ArticleSidebar } from "../components/article_sidebar/article_sidebar";

patch(FormRenderer.prototype, {
  setup() {
    super.setup();
    onMounted(() => {
      const sidebarContainer = document.querySelector(
        ".article_sidebar_container"
      );
      if (sidebarContainer) {
        if (sidebarContainer.children.length === 0) {
          mount(ArticleSidebar, sidebarContainer, {
            props: {},
            parent: this,
          });
        }
      }

      // Resizer logic
      const resizer = document.querySelector(".resizer");
      const sidebar = document.querySelector(".article_sidebar_container");

      let isResizing = false;

      if (resizer) {
        resizer.addEventListener("mousedown", (e) => {
          isResizing = true;
          document.addEventListener("mousemove", onMouseMove);
          document.addEventListener("mouseup", () => {
            isResizing = false;
            document.removeEventListener("mousemove", onMouseMove);
          });
        });
      }

      const onMouseMove = (e) => {
        if (!isResizing) return;
        const newWidth = e.clientX - sidebar.getBoundingClientRect().left;
        if (newWidth >= 250) {
          // Respect min-width
          sidebar.style.width = `${newWidth}px`;
        }
      };
    });
  },
});
