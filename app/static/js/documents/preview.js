import { renderPdf } from "./renderers/pdf.js";
import { renderImage } from "./renderers/image.js";
import { renderUnsupported } from "./renderers/unsupported.js";

export function renderPreview(document) {

    if (!document) {
        return;
    }

    const type = document.file_type.toLowerCase();

    switch (type) {

        case "pdf":
            renderPdf(document);
            break;

        case "png":
        case "jpg":
        case "jpeg":
        case "webp":
            renderImage(document);
            break;

        default:
            renderUnsupported(document);
    }

}