from collections import deque


def flood_fill_bfs(image, sr, sc, color):
    old = image[sr][sc]
    if old == color:
        return image

    rows, cols = len(image), len(image[0])
    image[sr][sc] = color
    queue = deque([(sr, sc)])

    while queue:
        r, c = queue.popleft()
        for nr, nc in ((r - 1, c), (r + 1, c), (r, c - 1), (r, c + 1)):
            if 0 <= nr < rows and 0 <= nc < cols and image[nr][nc] == old:
                image[nr][nc] = color
                queue.append((nr, nc))

    return image


print(flood_fill_bfs([[1, 1, 1], [1, 1, 0], [1, 0, 1]], 1, 1, 2))